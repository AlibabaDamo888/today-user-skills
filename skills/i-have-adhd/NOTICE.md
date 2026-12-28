# NOTICE — i-have-adhd（Today 改造版）

- 上游项目：i-have-adhd — https://github.com/ayghri/i-have-adhd
- 上游版本：v0.5.0（`package.json` 标注）
- 上游许可证：MIT（全文见同目录 `LICENSE`，未改动；© 2026 Ayoub Ghriss）

## 改了什么

1. **新增 `SKILL.md`（Today 外壳）**：上游 SKILL.md 是给编码助手的常驻输出规则（配斜杠命令 SessionStart hook 注入）。这里改成 Today 的技能说明：何时用、生效范围、十条规则精简中文版、Today 气泡/安全规则优先的边界、限制。
2. **上游规则全文保留为 `references/rules.md`**：去掉了 YAML 头，正文逐字保留。
3. **新增 `scripts/check_draft.py`**：Today 适配时新写的「发前体检」脚本，纯 Python 3 标准库、不联网。检查开场白、结尾客套、清单超 5 项、旁支插入、空泛含糊词，回显首末行。启发式提示，不是评分器。
4. **中文裁剪**：规则条目压缩为中文要点，并补充与 Today 对话风格（气泡、语气自然、该确认时确认）的衔接说明。
5. **未引入**：`hooks/`、`extensions/`、`evals/`、`tests/`、`scripts/`（上游维护脚本）、`INSTALL.md`、各宿主插件清单。这些依赖 Claude Code / OpenCode / Codex 等宿主，在 Today 不可用。

## 用法与限制

以本目录 `SKILL.md` 为准。模型按技能说明自觉执行；脚本只做表面检查。

## 许可说明

本改造版同样以 MIT 许可证发布，完整保留上游版权与许可声明。详见仓库根目录 `NOTICE.md`。
