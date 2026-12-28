#!/usr/bin/env python3
"""AI 腔体检：把文字里常见的 AI 写作套路标出来，供人工判断改不改。

启发式提示，不是 AIGC 检测器。命中不等于要改；上下文里合理的（引用、技术术语、
故意排比、真实对比）应保留。纯标准库，无网络请求。

用法：
    python3 check.py 文本.md
    cat 文本.md | python3 check.py -
    python3 check.py - --json
    python3 check.py - --strict     # 有命中时退出码 1（默认恒为 0）
"""
from __future__ import annotations

import argparse
import json
import re
import sys

# (类别, 正则, 说明)。英文词用大小写不敏感匹配并带词边界。
RULES = [
    # A. 先铺垫再给信息
    ("not-x-but-y", r"\b(not\s+(?:just|only|merely|about)\s+[^.!?\n]{1,60}?[,\u2014-]\s*(?:but|it'?s|it is)\b)", "不是 X 而是 Y 的模板句：删掉没人主张过的那半句"),
    ("not-x-but-y", r"\b(rather than simply|less about [^.!?\n]{1,40} more about)\b", "对比模板：确认两边都在传达信息再保留"),
    ("run-up", r"\b(let'?s dive in|here'?s the thing|here'?s what you need to know|the part (?:nobody|no one) tells you)\b", "铺垫式开场：直接说事"),
    ("run-up", r"\b(i'?m thrilled to (?:announce|share)|i am thrilled to (?:announce|share)|in today'?s [a-z]+|in an era of)\b", "套路开场白/时代背景：直接给结论"),
    ("argue-with-no-one", r"\b(i'?m not saying|don'?t get me wrong|some might say|a tempting approach would be)\b", "跟没人提出过的观点辩论：有真实取舍才保留"),
    ("closer", r"\b(that'?s the real win|let that sink in|this matters because|at its core|what really matters|the deeper issue)\b", "收尾升华/听起来很深的说法：换成具体事实"),
    ("summary-tag", r"\b(in conclusion|in summary|to sum up|all in all|ultimately,|overall,)\b", "总结标签：如果上一句已经说清，删掉"),
    # C. 虚词、夸大
    ("ai-word", r"\b(delv(?:e|es|ed|ing)|tapestry|testament|showcas(?:e|es|ed|ing)|underscor(?:e|es|ed|ing)|pivotal|intricat(?:e|ely)|meticulous(?:ly)?|seamless(?:ly)?|leverage|realm|landscape|elevat(?:e|ing)|unleash(?:ing)?|embark|game[- ]changer|revolutioniz(?:e|ing)|cutting[- ]edge|holistic|synerg(?:y|ies)|foster(?:ing)?|robust)\b", "AI 高频词：换成一个具体的动词或名词，或删掉"),
    ("ai-word", r"\b(moreover|furthermore|additionally|consequently)\b", "书面连接词堆砌：句间关系靠内容，不靠信号词"),
    ("hedge-stack", r"\b(could potentially|might arguably|it could be argued|it is important to note that|it is worth noting that|needless to say)\b", "堆叠的模糊限定/提醒句：直接说"),
    ("inflated", r"\b(the kind of [a-z]+ that|changed how teams think about work|a testament to|stands as a|serves as a|plays a (?:vital|crucial|key|pivotal) role)\b", "夸大意义：给出数字或结果，不替读者作结论"),
    # E. 聊天残留
    ("chatbot-residue", r"\b(i hope this helps|hope (?:that|this) helps|let me know if (?:you|there)|feel free to (?:ask|reach out)|happy to help|i'?d be happy to|as an ai\b|great question|sure!|certainly!)", "客服腔残留：删掉，直接交付"),
    ("disclaimer", r"\b(it depends on [^.!?\n]{1,60}|this is not (?:legal|financial|medical) advice)\b", "免责套话：只留读者真正需要知道的前提"),
    # D. 排版
    ("bold-decoration", r"\*\*[^*\n]{2,40}\*\*", "加粗当装饰：提示用；标签式加粗可以留"),
    ("curly-quotes", r"[\u201c\u201d\u2018\u2019]", "弯引号：英文正文里换成直引号（引用原文除外）"),
    # 中文常见套路
    ("zh-pattern", r"不是[^，。！？\n]{1,20}，而是|不仅仅是[^，。！？\n]{1,20}，更是|不是[^，。！？\n]{1,20}的简单叠加", "中文「不是…而是…」模板句"),
    ("zh-pattern", r"在这个[^，。！？\n]{1,15}的时代|在当今[^，。！？\n]{1,15}的(?:时代|背景下)|随着[^，。！？\n]{1,15}的不断发展", "时代背景开场：直接说事"),
    ("zh-pattern", r"值得注意的是|值得一提的是|不得不说|毋庸置疑|毫无疑问|不言而喻|可想而知", "评论式插入语：删掉后句子常常更利落"),
    ("zh-pattern", r"综上所述|总而言之|总的来说|由此可见", "总结标签：内容已经说清就删"),
    ("zh-ai-word", r"赋能|闭环|抓手|底层逻辑|深度融合|全方位|助力|打造|开启新篇章|新范式|新高度|新境界|格局|见证了|彰显|诠释|堪称|悄然|浪潮|画卷|密码|基因|底色|温度", "中文 AI/公文高频词：换成具体动作或事实"),
    ("zh-ai-word", r"首先[，、].{0,80}其次[，、].{0,80}(?:最后|再次)|其一[，、].{0,80}其二[，、]", "机械分点：要点之间本来没有先后就删掉序号"),
    ("zh-hedge", r"在一定程度上|从某种意义上(?:说|来看)|可以说[，,]|众所周知", "空泛限定/众所周知：要么给依据，要么删"),
]

COMPILED = [(tag, re.compile(pat, re.I if tag[0] != "z" else 0), note) for tag, pat, note in RULES]


def scan(text: str) -> dict:
    lines = text.splitlines()
    hits = []
    for lineno, line in enumerate(lines, 1):
        for tag, rx, note in COMPILED:
            for m in rx.finditer(line):
                frag = m.group(0)
                hits.append({"line": lineno, "tag": tag, "match": frag[:80], "note": note})

    # 破折号密度：按每百字符计
    n_chars = len(text)
    dashes = len(re.findall(r"—|(?<= )--(?= )", text))
    dash_rate = round(dashes / max(n_chars, 1) * 500, 2)  # 每 500 字符

    # 句首重复：连续三句同一开头词
    sentences = [s.strip() for s in re.split(r"(?<=[.!?。！？])\s+|\n+", text) if s.strip()]
    starts = [re.match(r"[A-Za-z\u4e00-\u9fff]+", s) for s in sentences]
    starts = [m.group(0).lower() if m else "" for m in starts]
    repeat_runs = []
    run = 1
    for i in range(1, len(starts)):
        if starts[i] and starts[i] == starts[i - 1]:
            run += 1
            if run == 3:
                repeat_runs.append({"sentence": i - 1, "start": starts[i]})
        else:
            run = 1

    bold = len(re.findall(r"\*\*[^*\n]{2,40}\*\*", text))
    return {
        "chars": n_chars,
        "sentences": len(sentences),
        "hits": hits,
        "dash_count": dashes,
        "dash_per_500_chars": dash_rate,
        "dash_flag": dashes >= 3 and dash_rate >= 1.5,
        "repeated_openings": repeat_runs,
        "bold_count": bold,
        "bold_flag": bold >= 3 and bold >= max(len(lines), 1) * 0.4,
    }


def render(result: dict, text: str, top: int) -> str:
    hits = result["hits"]
    out = []
    if not hits:
        out.append("体检：没扫到常见 AI 腔套路（启发式，不代表文字一定自然）。")
    else:
        out.append(f"体检：扫到 {len(hits)} 处可疑套路（启发式提示，仅供参考）。")
        lines = text.splitlines()
        grouped = {}
        for h in hits:
            grouped.setdefault((h["tag"], h["note"]), []).append(h)
        for (tag, note), items in sorted(grouped.items(), key=lambda kv: -len(kv[1])):
            out.append(f"- {tag} ×{len(items)} — {note}")
            for h in items[:top]:
                out.append(f"    L{h['line']}: …{h['match']}… ｜ {lines[h['line'] - 1].strip()[:120]}")
            if len(items) > top:
                out.append(f"    …另有 {len(items) - top} 处")
    if result["dash_flag"]:
        out.append(f"- 破折号偏多：{result['dash_count']} 个，约每 500 字符 {result['dash_per_500_chars']} 个")
    if result["repeated_openings"]:
        out.append(f"- 连续三句同一开头：{len(result['repeated_openings'])} 处")
    if result["bold_flag"]:
        out.append(f"- 加粗偏多：{result['bold_count']} 处，注意是不是装饰性加粗")
    out.append(f"（共 {result['chars']} 字符 / {result['sentences']} 句）")
    return "\n".join(out)


def main() -> int:
    ap = argparse.ArgumentParser(description="AI 腔体检（启发式）")
    ap.add_argument("path", help="文本文件路径，或 - 读标准输入")
    ap.add_argument("--json", action="store_true", help="输出 JSON")
    ap.add_argument("--top", type=int, default=3, help="每类最多列几处（默认 3）")
    ap.add_argument("--strict", action="store_true", help="有命中时退出码 1")
    args = ap.parse_args()

    if args.path == "-":
        text = sys.stdin.read()
    else:
        with open(args.path, encoding="utf-8") as fh:
            text = fh.read()

    result = scan(text)
    if args.json:
        print(json.dumps(result, ensure_ascii=False, indent=2))
    else:
        print(render(result, text, args.top))
    if args.strict and (result["hits"] or result["dash_flag"] or result["bold_flag"]):
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
