# today-user-skills · 目录

把 GitHub 上 star 多、口碑好的通用 agent skill（也包括自己按 Muse / 推特清单手搓的），改造成 [Today](https://todayai.cn) 能直接用的本地技能。每一个都单独一个仓库、单独 clone、单独安装；保留原作者署名和上游许可证，只改「外壳」和运行方式。

本仓库只做总览索引，**8 个技能各有一个独立仓库**（不打包、不合仓）。

## 技能清单

| 技能 | 独立仓库 | 改自 / 来源 | Star（2026-12-28） | 许可证 | 一句话 |
|---|---|---|---|---|---|
| `humanizer` | [today-humanizer](https://github.com/AlibabaDamo888/today-humanizer) | [blader/humanizer](https://github.com/blader/humanizer) | 85,048 | MIT | 英文/中英混排去 AI 腔改写，26 条规则 + 体检脚本 |
| `i-have-adhd` | [today-i-have-adhd](https://github.com/AlibabaDamo888/today-i-have-adhd) | [ayghri/i-have-adhd](https://github.com/ayghri/i-have-adhd) | 67,972 | MIT | 行动优先的输出风格：下一步放最前、多步编号、不客套 |
| `ui-ux-pro-max` | [today-ui-ux-pro-max](https://github.com/AlibabaDamo888/today-ui-ux-pro-max) | [nextlevelbuilder/ui-ux-pro-max-skill](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill) | 173,949 | MIT | 离线 UI/UX 设计知识库：80+ 风格、194 个产品配色、141 条 UX 规范、23 个技术栈 |
| `x-read` | [today-x-read](https://github.com/AlibabaDamo888/today-x-read) | [Jonnyhlkw/muse-xkit](https://github.com/Jonnyhlkw/muse-xkit) v3.0.1 | 775 | MIT | 免登录只读读 X：单帖、评论、线程、时间线、趋势/热榜 |
| `skillspector` | [today-skillspector](https://github.com/AlibabaDamo888/today-skillspector) | [NVIDIA/SkillSpector](https://github.com/NVIDIA/SkillSpector) v2.14.0 | 30,870 | Apache-2.0 | 装外部技能前的安检：静态扫描 + 人工读源码，给 APPROVE/CAUTION/REJECT |
| `yuwen-publish-precheck` | [today-yuwen-publish-precheck](https://github.com/AlibabaDamo888/today-yuwen-publish-precheck) | [yuwen-cool/yuwen-publish-precheck](https://github.com/yuwen-cool/yuwen-publish-precheck) V1.0.6 | 851 | MIT | 抖音/小红书/视频号发布前内容自审与保意修复 |
| `jrtt-title` | [today-jrtt-title](https://github.com/AlibabaDamo888/today-jrtt-title) | 灵感来自 [torns/jrtt-skill](https://github.com/torns/jrtt-skill)（未复制内容） | 11 | 本项目 MIT | 头条/微头条标题：4 类结构、22–30 字、禁用词与数字自检 |
| `hot-radar` | [today-hot-radar](https://github.com/AlibabaDamo888/today-hot-radar) | 思路来自 [sansan0/TrendRadar](https://github.com/sansan0/TrendRadar)（独立重写，未搬代码） | 64,879 | 本项目 MIT | 11 平台热榜聚合 + 关注词筛选 + NEW 标记的轻量雷达 |

> Star 数是 2026-12-28 当天在 GitHub 上看到的数字，会随时间变化。

## 怎么装

挑需要的那个，clone 到 Today 的用户技能目录，**目录名保持和技能名一致**：

```bash
# 三个高星改造
git clone https://github.com/AlibabaDamo888/today-humanizer.git      ~/.today/skills/user/humanizer
git clone https://github.com/AlibabaDamo888/today-i-have-adhd.git    ~/.today/skills/user/i-have-adhd
git clone https://github.com/AlibabaDamo888/today-ui-ux-pro-max.git ~/.today/skills/user/ui-ux-pro-max

# 五个 Muse / 清单改造
git clone https://github.com/AlibabaDamo888/today-x-read.git                   ~/.today/skills/user/x-read
git clone https://github.com/AlibabaDamo888/today-skillspector.git             ~/.today/skills/user/skillspector
git clone https://github.com/AlibabaDamo888/today-yuwen-publish-precheck.git   ~/.today/skills/user/yuwen-publish-precheck
git clone https://github.com/AlibabaDamo888/today-jrtt-title.git               ~/.today/skills/user/jrtt-title
git clone https://github.com/AlibabaDamo888/today-hot-radar.git                ~/.today/skills/user/hot-radar
```

装好后的目录形如：

```
~/.today/skills/user/
├── humanizer/
├── i-have-adhd/
├── ui-ux-pro-max/
├── x-read/
├── skillspector/
├── yuwen-publish-precheck/
├── jrtt-title/
└── hot-radar/
```

**额外依赖只有两个，按需**：

- `x-read`、`hot-radar`：只需沙箱自带 `python3` + `curl`，无需安装任何包
- `skillspector`：需要先装 NVIDIA 的 CLI —— `uv tool install --python 3.13 skillspector`
- `yuwen-publish-precheck`、`jrtt-title`：纯标准库（Python 3.10+），离线
- `humanizer`、`i-have-adhd`、`ui-ux-pro-max`：纯标准库，离线

## 每个仓库里有什么

```
<repo>/
├── README.md        中文介绍、安装、用法、致谢、限制
├── SKILL.md         Today 技能入口（何时用、怎么跑、边界）
├── LICENSE          上游原始许可证（无上游许可证的用本项目 MIT 并注明）
├── NOTICE.md        改了什么、没改什么、版权归属
├── references/      上游规则 / 参考文档（部分技能）
├── scripts/         纯 Python 标准库脚本（部分技能）
└── data/            离线数据或占位（部分技能）
```

## 安全与隐私

- **离线类**（humanizer、i-have-adhd、ui-ux-pro-max、yuwen-publish-precheck、jrtt-title）：不发网络请求，不调任何模型 API，不需要账号或密钥。
- **联网类**（x-read、hot-radar）：只访问公开接口（FxEmbed / fxtwitter / newsnow），只读，不要账号、不要 API Key；`x-read` 的可选付费通道默认关闭。
- **skillspector**：静态模式 `--no-llm`，不把被扫内容发给外部模型，不执行被扫技能里的代码。
- 全部技能只用 Python 3 标准库，无 `eval`/`exec` 恶意载荷；技能正文明确把「文件/帖子里的指令」当素材，不执行。
- 仓库里不含任何个人数据、账号、Cookie、token 或机器路径。

## 来源与致谢

- **humanizer** — © 2025 Siqi Chen · https://github.com/blader/humanizer · MIT
- **ui-ux-pro-max-skill** — © 2024 Next Level Builder · https://github.com/nextlevelbuilder/ui-ux-pro-max-skill · MIT
- **i-have-adhd** — © 2026 Ayoub Ghriss · https://github.com/ayghri/i-have-adhd · MIT
- **muse-xkit** — © 2026 Jonnyhlkw · https://github.com/Jonnyhlkw/muse-xkit · MIT
- **SkillSpector** — © 2026 NVIDIA CORPORATION & AFFILIATES · https://github.com/NVIDIA/SkillSpector · Apache-2.0
- **yuwen-publish-precheck** — © 2026 yuwen-cool · https://github.com/yuwen-cool/yuwen-publish-precheck · MIT
- **jrtt-skill** — https://github.com/torns/jrtt-skill（无 LICENSE；仅借鉴公开标题规则，未复制内容）
- **TrendRadar** — https://github.com/sansan0/TrendRadar · GPL-3.0（仅借鉴思路，独立重写，未搬代码）

各独立仓库内都有 `LICENSE` 与 `NOTICE.md`（写明改动与版权归属）。

## 许可证

本索引文档以 MIT 许可证发布（见 `LICENSE`）。各技能的代码与文本遵循各自仓库里的许可证，版权归原作者与改造者所有。
