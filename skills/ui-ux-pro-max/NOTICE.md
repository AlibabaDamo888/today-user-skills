# NOTICE — ui-ux-pro-max（Today 改造版）

- 上游项目：ui-ux-pro-max-skill — https://github.com/nextlevelbuilder/ui-ux-pro-max-skill
- 上游技能目录：`.claude/skills/ui-ux-pro-max/`（仓库 clone 于 2026-12-28，默认分支 `main`）
- 上游许可证：MIT，© 2024 Next Level Builder（全文见同目录 `LICENSE`，未改动）

## 改了什么

1. **`SKILL.md`**：
   - 重写 frontmatter：补中文 `description`（路由用），加 `metadata.version`、`metadata.upstream` 和 Today 的 `today.category` / `include_in_prompt`。
   - 在开头加一段中文「Today 改造版」说明：何时用、怎么跑、限制。
   - 调用示例里的 `python scripts/search.py` 全部替换为 `python3 ~/.today/skills/user/ui-ux-pro-max/scripts/search.py`；路径与 Python 说明按 Today 沙箱改写。
   - 其余英文正文（查询契约、工作流、各步骤、验证规则）保持上游原样。
2. **脚本与数据未改**：`scripts/core.py`、`design_system.py`、`preview.py`、`reasoning_contract.py`、`search.py` 和 `data/` 下全部 CSV/JSON 逐字复制，未做任何修改。
3. **未搬运**：上游仓库根目录的展示用 README、演示 GIF/截图、其他子技能（`ui-ux-pro-max` 主目录以外的内容）。`scripts/validate_data.py` 和 `scripts/tests/` 是维护者校验/测试用，运行技能不需要，未包含。

## 运行环境

Python 3.x 标准库即可，不联网、不需要安装依赖或 API Key。`--persist` / `--preview` 会写文件，只在用户指定输出目录时使用；预览 HTML 只引用 Google Fonts 链接，不抓取。

## 用法与限制

以本目录 `SKILL.md` 为准。数据以英文为主，中文查询走内置同义映射；结果是设计建议。

## 许可说明

本改造版同样以 MIT 许可证发布，完整保留上游版权与许可声明。详见仓库根目录 `NOTICE.md`。
