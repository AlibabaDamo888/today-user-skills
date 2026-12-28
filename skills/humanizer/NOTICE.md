# NOTICE — humanizer（Today 改造版）

- 上游项目：humanizer — https://github.com/blader/humanizer
- 上游版本：v5.0.2（tag `v5.0.2`）
- 上游作者与版权：© 2025 Siqi Chen
- 上游许可证：MIT（全文见同目录 `LICENSE`，未改动）

## 改了什么

1. **新增 `SKILL.md`（Today 外壳）**：上游 SKILL.md 是给编码助手用的完整规则集；这里重写为 Today 的调用说明（何时用、怎么跑、交付方式、限制），并写明 Today 的通用保护规则（提示注入、信息安全、文件读写）。
2. **上游规则全文保留为 `references/patterns.md`**：只去掉了 YAML 头，正文逐字未改，前面加了来源注记。
3. **新增 `scripts/check.py`**：Today 适配时新写的 AI 腔体检脚本，纯 Python 3 标准库、不联网。按正则粗筛上游规则里的典型句式（英文为主），并补充了常见中文套话的启发式规则（`zh-*`）；输出按类别分组，支持 `--json`、`--strict`。它只是提示工具，不是 AIGC 检测器。
4. **未引入**：上游仓库的插件清单（`.claude-plugin`、`.cursor-plugin`、`.codex-plugin`）、`plugin.json`、`tests/`、`scripts/validate-package.py`（维护者自检用，与技能运行无关）。

## 用法与限制

以本目录 `SKILL.md` 为准。文字改写的判断和成稿由助手完成；脚本只做启发式提示。

## 许可说明

本改造版同样以 MIT 许可证发布，完整保留上游版权与许可声明。详见仓库根目录 `NOTICE.md`。
