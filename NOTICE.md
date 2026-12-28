# NOTICE — 改造与版权说明

本仓库是一个**改造集合**，不是上游项目的官方发布。每个技能文件夹内都保留了上游原始 `LICENSE`，并各自有一份 `NOTICE.md` 说明改动。

## 上游项目

| 技能目录 | 上游项目 | 版权 | 许可证 |
|---|---|---|---|
| `skills/humanizer` | https://github.com/blader/humanizer （v5.0.2） | © 2025 Siqi Chen | MIT |
| `skills/ui-ux-pro-max` | https://github.com/nextlevelbuilder/ui-ux-pro-max-skill | © 2024 Next Level Builder | MIT |
| `skills/i-have-adhd` | https://github.com/ayghri/i-have-adhd （v0.5.0） | © 2026 Ayoub Ghriss | MIT |

上游许可证全文见各目录 `LICENSE`（均未修改）。按 MIT 条款，上游版权与许可声明随副本保留。

## 改造内容摘要

| 技能 | 上游原样保留 | 我们改的 / 新增的 |
|---|---|---|
| `humanizer` | `references/patterns.md`（SKILL.md 正文全文）；`LICENSE` | 新写 Today 外壳 `SKILL.md`；新增 `scripts/check.py`（AI 腔体检，纯标准库） |
| `ui-ux-pro-max` | `scripts/*.py` 5 个运行脚本、`data/` 全部 CSV/JSON（含数据来源与字体许可记录）、`references/*.md`、`LICENSE` | 改 `SKILL.md`：中文 description、Today frontmatter、路径 `python3 ~/.today/skills/user/...`、开头中文说明；未搬运上游展示用 README/图片及其他子技能 |
| `i-have-adhd` | `references/rules.md`（SKILL.md 正文全文）；`LICENSE` | 新写 Today 外壳 `SKILL.md`（十条规则中文精简版 + Today 气泡与安全边界）；新增 `scripts/check_draft.py`（发前体检，纯标准库）；未移植 hook/扩展/评测 |

## 新增部分的许可

本仓库原创的改动（Today 外壳 `SKILL.md` 的中文说明与流程、两个体检脚本、README、NOTICE）同样以 MIT 许可证发布，见根目录 `LICENSE`。上游保留部分仍归原作者所有。

## 安全声明

- 无网络请求、无遥测、无账号/密钥要求、无第三方 pip/npm 依赖；只用 Python 3 标准库。
- 无 `eval`、`exec`、子进程调用或动态代码加载。
- 写文件仅限 `ui-ux-pro-max` 的 `--persist` / `--preview` / `--tokens` 显式导出（写到用户指定的输出目录）。

## 备注

- Star 数（查询日期 2026-12-28）为当时 GitHub 仓库页显示值，仅作选源依据，不构成对上游现状的持续陈述。
- 「Today」改造版与上述上游作者无关，未获其背书。
