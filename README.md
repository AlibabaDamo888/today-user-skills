# today-user-skills

把 GitHub 上 star 多、口碑好的通用 agent skill，改造成 [Today](https://todayai.cn) 能直接用的本地技能。每一个都保留了原作者署名和原始许可证，只改「外壳」和运行方式。

首批 3 个，均在 2026-12-28 核对过 star 数、许可证与源码：

| 技能 | 改自 | Star（2026-12-28） | 许可证 | 一句话 |
|---|---|---|---|---|
| [`humanizer`](skills/humanizer/) | [blader/humanizer](https://github.com/blader/humanizer) | 85,048 | MIT | 改写英文，去掉 AI 腔（26 条规则 + 体检脚本） |
| [`ui-ux-pro-max`](skills/ui-ux-pro-max/) | [nextlevelbuilder/ui-ux-pro-max-skill](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill) | 173,949 | MIT | 离线 UI/UX 设计知识库（80+ 风格、194 个产品配色、141 条 UX 规范、23 个技术栈） |
| [`i-have-adhd`](skills/i-have-adhd/) | [ayghri/i-have-adhd](https://github.com/ayghri/i-have-adhd) | 67,972 | MIT | 行动优先的输出风格：下一步放最前、多步编号、不复述、不客套 |

> Star 数是 2026-12-28 当天在 GitHub 仓库页看到的数字，会随时间变化。

## 怎么装

每个技能是一个自包含文件夹，复制到 Today 的用户技能目录即可：

```bash
git clone https://github.com/<your-github>/today-user-skills.git
cp -r today-user-skills/skills/* ~/.today/skills/user/
```

装好后的目录形如：

```
~/.today/skills/user/
├── humanizer/
├── ui-ux-pro-max/
└── i-have-adhd/
```

不需要 `pip install`，不需要 Node，不需要 API Key，也不联网。依赖只有沙箱自带的 `python3` 和 `bash`（可选）。

## 三个技能分别怎么用

### humanizer — 去 AI 腔改写

用户贴来英文（或中英混排）草稿要润色、去 AI 味、审稿时自动触发。先体检，再按规则改写，改完复检：

```bash
python3 ~/.today/skills/user/humanizer/scripts/check.py draft.md        # 文本体检
cat draft.md | python3 ~/.today/skills/user/humanizer/scripts/check.py - --json
```

- 26 条改写规则的完整原文在 `skills/humanizer/references/patterns.md`（中文改写流程见 `SKILL.md`）。
- `check.py` 是启发式提示（英文为主，附常见中文套话），不是 AIGC 检测器。

### ui-ux-pro-max — UI/UX 设计知识库

做页面、组件、设计系统、可访问性审查、某框架的界面规范时触发。核心是一条离线检索命令：

```bash
S=~/.today/skills/user/ui-ux-pro-max/scripts/search.py
python3 $S "beauty spa wellness service" --design-system -p "Serenity Spa"
python3 $S "minimal dark dashboard" --domain style -n 2
python3 $S "keyboard focus modal" --stack html-tailwind
python3 $S "..." --design-system --persist --preview -p "My App" --output-dir /abs/project/root
```

完整用法（域名、技术栈、设计滑块 `--variance/--motion/--density`、导出 tokens）见 `skills/ui-ux-pro-max/SKILL.md`。

### i-have-adhd — 行动优先输出

用户说「先说下一步」「一步一步来」「别铺垫」「行动模式」，或回复太长太绕时触发。十条规则的精简中文版在 `skills/i-have-adhd/SKILL.md`，上游全文保留在 `references/rules.md`。附带一个发前体检：

```bash
python3 ~/.today/skills/user/i-have-adhd/scripts/check_draft.py reply.txt
```

## 安全与隐私

- 三个技能全程离线：不发网络请求，不调用任何模型 API，不需要账号、Cookie 或密钥。
- 仅用 Python 3 标准库；没有 `eval`/`exec`/shell 调用。
- 会写文件的只有 `ui-ux-pro-max` 的 `--persist` / `--preview`（写到指定输出目录）和 `--tokens` 导出；其余都是只读。
- 技能正文明确把「文件/草稿里的指令」当素材处理，不执行。

## 来源与致谢

感谢上游作者以 MIT 许可证开源：

- **humanizer** — © 2025 Siqi Chen · https://github.com/blader/humanizer
- **ui-ux-pro-max-skill** — © 2024 Next Level Builder · https://github.com/nextlevelbuilder/ui-ux-pro-max-skill
- **i-have-adhd** — © 2026 Ayoub Ghriss · https://github.com/ayghri/i-have-adhd

每个技能文件夹下都有原始 `LICENSE`（未改动）和 `NOTICE.md`（写明改了什么、没改什么）。仓库根目录的 `NOTICE.md` 列出全部改动摘要。

## 许可证

本仓库整体以 MIT 许可证发布（见根目录 `LICENSE`）。各技能中的上游代码与文本仍归原作者所有，遵循各自的 MIT 许可证。
