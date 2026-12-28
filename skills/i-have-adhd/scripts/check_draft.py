#!/usr/bin/env python3
"""发前体检：检查给用户的回复草稿是否违背 i-have-adhd 规则。

规则来自 ayghri/i-have-adhd，按 Today 对话场景裁剪。纯标准库、不联网、启发式。
用法：
    python3 check_draft.py draft.txt
    cat draft.txt | python3 check_draft.py -
    python3 check_draft.py draft.txt --json
    python3 check_draft.py draft.txt --strict   # 有发现时退出码 1
"""
from __future__ import annotations

import argparse
import json
import re
import sys

OPENERS = [
    r"great question", r"let me\b", r"let’s\b", r"let's\b", r"i'll\b", r"i will\b",
    r"sure\s*[!!.,]", r"certainly\b", r"looking at your", r"to answer your question",
    r"^好的[，,！!]", r"^没问题[，,！!]", r"^没问题", r"^当然(可以|没问题)?[，,！!]", r"^好问题",
    r"^让我(来|先)?", r"^我(来|先)(帮你|看看|查一下)", r"^我来", r"^先(让我|帮你)",
]
CLOSERS = [
    r"let me know if", r"hope (?:this|that) helps", r"happy to (?:clarify|help)",
    r"feel free to (?:ask|reach out|let me know)", r"anything else\??\s*$",
    r"希望(这|以上)?(些)?(内容)?对你有(所)?帮助", r"如果你还有(任何)?问题",
    r"如有(任何)?(其他)?问题", r"还有什么(需要|我可以)", r"随时(告诉|找)我", r"欢迎随时",
]
HEDGES = [r"\bperhaps\b", r"\bpossibly\b", r"\bcould possibly\b", r"\bmight\b", r"\bmaybe\b",
          r"也许", r"或许", r"可能(会|是)", r"大概吧"]
PREAMBLE = [r"^(好|嗯|行)[，,。!！]", r"^(好的|嗯嗯)[，,]", r"^这个(问题|事情|任务)[，,]"]

LIST_ITEM = re.compile(r"^\s{0,3}(?:[-*+]|\d+[.)、])\s+\S")


def scan(text: str) -> dict:
    lines = text.splitlines()
    stripped = [ln.strip() for ln in lines if ln.strip()]
    findings = []
    if not stripped:
        return {"chars": 0, "first": "", "last": "", "findings": []}

    first = stripped[0]
    last = stripped[-1]

    def hit(kind, msg, frag):
        findings.append({"kind": kind, "message": msg, "match": frag[:100]})

    for pat in OPENERS:
        m = re.search(pat, first, re.I)
        if m:
            hit("opener", "开头先宣告/客套：删掉第一句，直接给答案", m.group(0))
            break
    for pat in PREAMBLE:
        m = re.search(pat, first)
        if m:
            hit("preamble", "语气词开场：能删就删", m.group(0))
    for pat in CLOSERS:
        if re.search(pat, last, re.I):
            hit("closer", "结尾套话/「还有什么需要」：删掉，答完就停", last[-80:])
            break
    ends_q = re.search(r"[?？]\s*$", last)
    if ends_q and len(last) <= 60 and re.search(r"(?:需要(我)?|要(不要)?我|要不要|可以吗|好吗|want me to|should i|shall i)", last, re.I):
        hit("permission-ask", "结尾问「要不要我做」：能直接做就直接做，不能做就说清卡在哪", last)

    body = "\n".join(stripped[1:-1]) if len(stripped) > 2 else ""
    if re.search(r"\bby the way\b|另外[，,]?顺便|顺便说一下", body, re.I):
        hit("tangent", "中途插播旁支：做完第一件事再把它作为另一个问题提出", "by the way / 顺便")

    for pat in HEDGES:
        for ln in stripped:
            m = re.search(pat, ln, re.I)
            if m:
                ctx = ln[max(0, m.start() - 15): m.end() + 15]
                hit("hedge", "空泛的含糊词：真的有不确定才留，并说出不确定在哪", ctx)
                break
        else:
            continue
        break

    # 列表每块超过 5 项
    block = 0
    start_line = None
    for i, ln in enumerate(lines, 1):
        if LIST_ITEM.match(ln):
            if block == 0:
                start_line = i
            block += 1
        else:
            if block > 5:
                hit("list-cap", f"列表 {block} 项（第 {start_line} 行起）：默认压到 5 项以内，其余按需再给", f"L{start_line} 起 {block} 项")
            block = 0
    if block > 5:
        hit("list-cap", f"列表 {block} 项（第 {start_line} 行起）：默认压到 5 项以内", f"L{start_line} 起 {block} 项")

    # 首尾测试：只有首行+末行，读者能否知道做了什么、下一步是什么
    return {
        "chars": len(text),
        "first": first[:200],
        "last": last[:200],
        "findings": findings,
        "structural_ok": not any(f["kind"] in ("opener", "closer", "list-cap") for f in findings),
    }


def main() -> int:
    ap = argparse.ArgumentParser(description="i-have-adhd 发前体检（启发式）")
    ap.add_argument("path", help="草稿文件路径，或 - 读标准输入")
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--strict", action="store_true", help="有发现时退出码 1")
    args = ap.parse_args()
    text = sys.stdin.read() if args.path == "-" else open(args.path, encoding="utf-8").read()
    r = scan(text)
    if args.json:
        print(json.dumps(r, ensure_ascii=False, indent=2))
    else:
        if not r["findings"]:
            print(f"发前体检：没发现问题（{r['chars']} 字符）。")
        else:
            print(f"发前体检：{len(r['findings'])} 处可改（{r['chars']} 字符）")
            for f in r["findings"]:
                print(f"- [{f['kind']}] {f['message']}\n    → {f['match']}")
        print(f"首行: {r['first'][:80]}\n末行: {r['last'][:80]}")
    if args.strict and r["findings"]:
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
