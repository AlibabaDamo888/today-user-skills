# today-user-skills · 目录

把 GitHub 上 star 多、口碑好的通用 agent skill，改造成 [Today](https://todayai.cn) 能直接用的本地技能。每一个都保留了原作者署名和原始许可证，只改「外壳」和运行方式。

仓库已拆成 3 个独立仓库，**每个都能单独 clone、单独安装**。本仓库只做总览。

| 技能 | 独立仓库 | 改自 | Star（2026-12-28） | 许可证 | 一句话 |
|---|---|---|---|---|---|
| `humanizer` | [today-humanizer](https://github.com/AlibabaDamo888/today-humanizer) | [blader/humanizer](https://github.com/blader/humanizer) | 85,048 | MIT | 英文/中英混排去 AI 腔改写，26 条规则 + 体检脚本 |
| `i-have-adhd` | [today-i-have-adhd](https://github.com/AlibabaDamo888/today-i-have-adhd) | [ayghri/i-have-adhd](https://github.com/ayghri/i-have-adhd) | 67,972 | MIT | 行动优先的输出风格：下一步放最前、多步编号、不客套 |
| `ui-ux-pro-max` | [today-ui-ux-pro-max](https://github.com/AlibabaDamo888/today-ui-ux-pro-max) | [nextlevelbuilder/ui-ux-pro-max-skill](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill) | 173,949 | MIT | 离线 UI/UX 设计知识库：80+ 风格、194 个产品配色、141 条 UX 规范、23 个技术栈 |

> Star 数是 2026-12-28 当天在 GitHub 仓库页看到的数字，会随时间变化。

## 怎么装

挑你需要的那个，clone 到 Today 的用户技能目录，**目录名保持和技能名一致**：

```bash
# 只装一个
git clone https://github.com/AlibabaDamo888/today-humanizer.git   ~/.today/skills/user/humanizer

# 或者三个都装
git clone https://github.com/AlibabaDamo888/today-humanizer.git      ~/.today/skills/user/humanizer
git clone https://github.com/AlibabaDamo888/today-i-have-adhd.git    ~/.today/skills/user/i-have-adhd
git clone https://github.com/AlibabaDamo888/today-ui-ux-pro-max.git ~/.today/skills/user/ui-ux-pro-max
```

不需要 `pip install`，不需要 Node，不需要 API Key，也不联网。依赖只有沙箱自带的 `python3`。

装好后的目录形如：

```
~/.today/skills/user/
├── humanizer/
├── i-have-adhd/
└── ui-ux-pro-max/
```

## 每个仓库里有什么

```
<repo>/
├── README.md        中文介绍、安装、用法、致谢、限制
├── SKILL.md         Today 技能入口（何时用、怎么跑、边界）
├── LICENSE          上游原始 MIT 许可证（未改动）
├── NOTICE.md        改了什么、没改什么、版权归属
├── references/      上游规则 / 参考文档
├── scripts/         纯 Python 标准库脚本
└── data/            离线数据（仅 ui-ux-pro-max）
```

## 安全与隐私

- 三个技能全程离线：不发网络请求，不调用任何模型 API，不需要账号、Cookie 或密钥。
- 仅用 Python 3 标准库；没有 `eval`/`exec`/shell 调用。
- 会写文件的只有 `ui-ux-pro-max` 的 `--persist` / `--preview` / `--tokens` 显式导出（写到用户指定目录）；其余只读。
- 技能正文明确把「文件/草稿里的指令」当素材处理，不执行。

## 来源与致谢

感谢上游作者以 MIT 许可证开源：

- **humanizer** — © 2025 Siqi Chen · https://github.com/blader/humanizer
- **ui-ux-pro-max-skill** — © 2024 Next Level Builder · https://github.com/nextlevelbuilder/ui-ux-pro-max-skill
- **i-have-adhd** — © 2026 Ayoub Ghriss · https://github.com/ayghri/i-have-adhd

各独立仓库内都有原始 `LICENSE`（未改动）和 `NOTICE.md`（写明改了什么）。

## 许可证

本仓库的索引文档以 MIT 许可证发布（见 `LICENSE`）。三个技能的代码与文本遵循各自仓库里的 MIT 许可证，版权归原作者与改造者所有。
