# today-user-skills · 目录

把 GitHub 上 star 多、口碑好的通用 agent skill（也包括自己按 Muse / 推特清单手搓的），改造成 [Today](https://todayai.cn) 能直接用的本地技能。每一个都单独一个仓库、单独 clone、单独安装；保留原作者署名和上游许可证，只改「外壳」和运行方式。

本仓库只做总览索引，**38 个技能各有一个独立仓库**（不打包、不合仓）：第一批 8 个，第二批 10 个，第三批 20 个。

每个独立仓库的 README 顶部都有一段**固定字段的 YAML 摘要**（`skill` / `what` / `use_when` / `not_for` / `triggers` / `install` / `commands` / `input` / `output` / `runtime` / `upstream` / `upstream_stars` / `license`），人和 AI 都能直接解析后照做；`SKILL.md` 开头都有「何时用 / 何时不用」速查段。仓库目录结构统一：`README.md`、`SKILL.md`、`LICENSE`、`NOTICE.md`，加上 `scripts/`、`references/` 等。

## 技能清单

### 第一批（8 个，2026-12-28）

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

### 第二批（10 个，2026-12-28）

| 技能 | 独立仓库 | 改自 / 来源 | Star（2026-12-28） | 许可证 | 一句话 |
|---|---|---|---|---|---|
| `interview-prep` | [today-interview-prep](https://github.com/AlibabaDamo888/today-interview-prep) | [Hisn00w/ASu-skills](https://github.com/Hisn00w/ASu-skills) | 7,207 | MIT | 把简历问穿的模拟面试：提取 Claim、按证据追问、复盘、弱项复练；含本地账本脚本 |
| `council` | [today-council](https://github.com/AlibabaDamo888/today-council) | [0xNyk/council-of-high-intelligence](https://github.com/0xNyk/council-of-high-intelligence) | 5,116 | MIT | 高智商议会：多位思想家分轮盲评、匿名互评、主席裁决 |
| `nuwa` | [today-nuwa](https://github.com/AlibabaDamo888/today-nuwa) | [alchaincyf/nuwa-skill](https://github.com/alchaincyf/nuwa-skill) | 41,438 | MIT | 女娲造人：调研→提炼思维框架→生成可运行的人物 Skill |
| `planning-with-files` | [today-planning-with-files](https://github.com/AlibabaDamo888/today-planning-with-files) | [OthmanAdi/planning-with-files](https://github.com/OthmanAdi/planning-with-files) | 28,837 | MIT | 多步任务写成 task_plan / findings / progress 三份文件，中断可续 |
| `baoyu-translate` | [today-baoyu-translate](https://github.com/AlibabaDamo888/today-baoyu-translate) | [JimLiu/baoyu-skills](https://github.com/JimLiu/baoyu-skills) | 28,778 | MIT | 宝玉式翻译：快翻/常翻/精翻三档，术语表、分块合并逐字校验 |
| `story-review` | [today-story-review](https://github.com/AlibabaDamo888/today-story-review) | [zenstory-ai/oh-story](https://github.com/zenstory-ai/oh-story) | 9,973 | MIT | 网文/短篇总编审稿（只诊不改）：卖点毒点、首屏、人设、跨章一致性 |
| `hook-extractor` | [today-hook-extractor](https://github.com/AlibabaDamo888/today-hook-extractor) | [sergebulaev/linkedin-skills](https://github.com/sergebulaev/linkedin-skills) | 8,232 | MIT | 拆解英文爆款帖子的 20 个钩子公式（F1–F20）+ 2026 体检 |
| `darwin-skill` | [today-darwin-skill](https://github.com/AlibabaDamo888/today-darwin-skill) | [alchaincyf/darwin-skill](https://github.com/alchaincyf/darwin-skill) | 7,486 | MIT | 给 SKILL.md 打分并盲评优化，只留有提升的改动、其余回滚 |
| `marketing-copy` | [today-marketing-copy](https://github.com/AlibabaDamo888/today-marketing-copy) | [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills) | 68,881 | MIT | 营销文案手册：6 个子技能（文案、改稿、内容策略、营销心理、点子、邮件） |
| `last30days` | [today-last30days](https://github.com/AlibabaDamo888/today-last30days) | [mvanhorn/last30days-skill](https://github.com/mvanhorn/last30days-skill) | 88,193 | MIT | 近 30 天热点研究：HN + GitHub 免 key 拉数 + WebSearch 补齐 + 聚类 |

### 第三批（20 个，2026-12-28）

| 技能 | 独立仓库 | 改自 / 来源 | Star（2026-12-28） | 许可证 | 一句话 |
|---|---|---|---|---|---|
| `khazix` | [today-khazix](https://github.com/AlibabaDamo888/today-khazix) | [KKKKhazix/khazix-skills](https://github.com/KKKKhazix/khazix-skills) | 24,855 | MIT | 写作与稿件体检：khazix-writer + hv-analysis 两个子技能 |
| `tech-doc-style` | [today-tech-doc-style](https://github.com/AlibabaDamo888/today-tech-doc-style) | [Fenng/Tech-Doc-Style-Chinese](https://github.com/Fenng/Tech-Doc-Style-Chinese) | 1,920 | MIT | 中文技术文档风格 lint：标点、中英混排、禁用词检查脚本 |
| `diagram-design` | [today-diagram-design](https://github.com/AlibabaDamo888/today-diagram-design) | [cathrynlavery/diagram-design](https://github.com/cathrynlavery/diagram-design) | 84,379 | MIT | 信息图/示意图设计规范 + 模板 + 自检与 SVG 导出脚本 |
| `prompt-master` | [today-prompt-master](https://github.com/AlibabaDamo888/today-prompt-master) | [nidhinjs/prompt-master](https://github.com/nidhinjs/prompt-master) | 17,517 | MIT | 提示词工程指南：结构、角色、示例与迭代 |
| `chinese-novelist` | [today-chinese-novelist](https://github.com/AlibabaDamo888/today-chinese-novelist) | [PenglongHuang/chinese-novelist-skill](https://github.com/PenglongHuang/chinese-novelist-skill) | 6,792 | MIT | 中文小说写作流水线：大纲→计划→逐章 + 字数校验脚本 |
| `youtube-script` | [today-youtube-script](https://github.com/AlibabaDamo888/today-youtube-script) | [Jakeschincariol/youtube-agent-skill](https://github.com/Jakeschincariol/youtube-agent-skill) | 12,118 | MIT | YouTube 视频全流程 11 子技能 + 21 条钩子公式打分脚本 |
| `deep-research` | [today-deep-research](https://github.com/AlibabaDamo888/today-deep-research) | [Weizhena/Deep-Research-skills](https://github.com/Weizhena/Deep-Research-skills) | 2,793 | MIT | 中文深度调研 5 步流水线 + JSON schema 校验 |
| `cangjie` | [today-cangjie](https://github.com/AlibabaDamo888/today-cangjie) | [kangarooking/cangjie-skill](https://github.com/kangarooking/cangjie-skill) | 13,984 | MIT | 拆书/长内容蒸馏成 skill 的元技能，带 doctor 自检 |
| `deep-paper-note` | [today-deep-paper-note](https://github.com/AlibabaDamo888/today-deep-paper-note) | [917Dhj/DeepPaperNote](https://github.com/917Dhj/DeepPaperNote) | 1,616 | MIT | 单篇论文精读 → 证据溯源笔记，可入 Obsidian |
| `translate-book` | [today-translate-book](https://github.com/AlibabaDamo888/today-translate-book) | [deusyu/translate-book](https://github.com/deusyu/translate-book) | 2,638 | MIT | 整本书翻译流水线：切块→逐块→合书/双语 |
| `teach` | [today-teach](https://github.com/AlibabaDamo888/today-teach) | [mattpocock/skills](https://github.com/mattpocock/skills) | 358,748 | MIT | 有状态的教学工作区：使命/记录/资源三文件 |
| `tutor` | [today-tutor](https://github.com/AlibabaDamo888/today-tutor) | [bevibing/tutor-skills](https://github.com/bevibing/tutor-skills) | 1,487 | MIT | 互动测验导师：诊断→复习→重练→进度 |
| `resume-skills` | [today-resume-skills](https://github.com/AlibabaDamo888/today-resume-skills) | [Paramchoudhary/ResumeSkills](https://github.com/Paramchoudhary/ResumeSkills) | 3,775 | MIT | 求职工具箱 10 子技能：按 JD 改简历、ATS、求职信、谈薪、offer 对比 |
| `zhangxuefeng` | [today-zhangxuefeng](https://github.com/AlibabaDamo888/today-zhangxuefeng) | [alchaincyf/zhangxuefeng-skill](https://github.com/alchaincyf/zhangxuefeng-skill) | 10,954 | MIT | 张雪峰视角思维顾问：升学/专业/职业选择 |
| `obsidian-notes` | [today-obsidian-notes](https://github.com/AlibabaDamo888/today-obsidian-notes) | [obsidianmd/obsidian-skills](https://github.com/obsidianmd/obsidian-skills) | 60,090 | MIT | Obsidian 笔记三件套：Markdown / Bases / Canvas |
| `unlazy` | [today-unlazy](https://github.com/AlibabaDamo888/today-unlazy) | [Leonxlnx/unlazy](https://github.com/Leonxlnx/unlazy) | 4,775 | MIT | 完成度纪律：先写验收闸门，凭证据报完成，带自检脚本 |
| `lenny-skills` | [today-lenny-skills](https://github.com/AlibabaDamo888/today-lenny-skills) | [RefoundAI/lenny-skills](https://github.com/RefoundAI/lenny-skills) | 1,661 | MIT | 产品与职场实战方法 14 子技能 |
| `book-methods` | [today-book-methods](https://github.com/AlibabaDamo888/today-book-methods) | [wondelai/skills](https://github.com/wondelai/skills) | 4,338 | MIT | 十本经典书的可执行方法：战略/谈判/定位/JTBD… |
| `brainstorming` | [today-brainstorming](https://github.com/AlibabaDamo888/today-brainstorming) | [obra/superpowers](https://github.com/obra/superpowers) | 344,635 | MIT | 动手前的需求澄清：一次只问一个问题再收敛 |
| `eli5` | [today-eli5](https://github.com/AlibabaDamo888/today-eli5) | [DreambigOu/ELI5](https://github.com/DreambigOu/ELI5) | 2,386 | MIT | 按听众水平讲明白：孩子/外行/同事/领导 |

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

# 第二批 10 个
git clone https://github.com/AlibabaDamo888/today-interview-prep.git        ~/.today/skills/user/interview-prep
git clone https://github.com/AlibabaDamo888/today-council.git              ~/.today/skills/user/council
git clone https://github.com/AlibabaDamo888/today-nuwa.git                 ~/.today/skills/user/nuwa
git clone https://github.com/AlibabaDamo888/today-planning-with-files.git  ~/.today/skills/user/planning-with-files
git clone https://github.com/AlibabaDamo888/today-baoyu-translate.git      ~/.today/skills/user/baoyu-translate
git clone https://github.com/AlibabaDamo888/today-story-review.git         ~/.today/skills/user/story-review
git clone https://github.com/AlibabaDamo888/today-hook-extractor.git       ~/.today/skills/user/hook-extractor
git clone https://github.com/AlibabaDamo888/today-darwin-skill.git         ~/.today/skills/user/darwin-skill
git clone https://github.com/AlibabaDamo888/today-marketing-copy.git       ~/.today/skills/user/marketing-copy
git clone https://github.com/AlibabaDamo888/today-last30days.git           ~/.today/skills/user/last30days
```

# 第三批 20 个
git clone https://github.com/AlibabaDamo888/today-khazix.git ~/.today/skills/user/khazix
git clone https://github.com/AlibabaDamo888/today-tech-doc-style.git ~/.today/skills/user/tech-doc-style
git clone https://github.com/AlibabaDamo888/today-diagram-design.git ~/.today/skills/user/diagram-design
git clone https://github.com/AlibabaDamo888/today-prompt-master.git ~/.today/skills/user/prompt-master
git clone https://github.com/AlibabaDamo888/today-chinese-novelist.git ~/.today/skills/user/chinese-novelist
git clone https://github.com/AlibabaDamo888/today-youtube-script.git ~/.today/skills/user/youtube-script
git clone https://github.com/AlibabaDamo888/today-deep-research.git ~/.today/skills/user/deep-research
git clone https://github.com/AlibabaDamo888/today-cangjie.git ~/.today/skills/user/cangjie
git clone https://github.com/AlibabaDamo888/today-deep-paper-note.git ~/.today/skills/user/deep-paper-note
git clone https://github.com/AlibabaDamo888/today-translate-book.git ~/.today/skills/user/translate-book
git clone https://github.com/AlibabaDamo888/today-teach.git ~/.today/skills/user/teach
git clone https://github.com/AlibabaDamo888/today-tutor.git ~/.today/skills/user/tutor
git clone https://github.com/AlibabaDamo888/today-resume-skills.git ~/.today/skills/user/resume-skills
git clone https://github.com/AlibabaDamo888/today-zhangxuefeng.git ~/.today/skills/user/zhangxuefeng
git clone https://github.com/AlibabaDamo888/today-obsidian-notes.git ~/.today/skills/user/obsidian-notes
git clone https://github.com/AlibabaDamo888/today-unlazy.git ~/.today/skills/user/unlazy
git clone https://github.com/AlibabaDamo888/today-lenny-skills.git ~/.today/skills/user/lenny-skills
git clone https://github.com/AlibabaDamo888/today-book-methods.git ~/.today/skills/user/book-methods
git clone https://github.com/AlibabaDamo888/today-brainstorming.git ~/.today/skills/user/brainstorming
git clone https://github.com/AlibabaDamo888/today-eli5.git ~/.today/skills/user/eli5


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
├── hot-radar/
├── interview-prep/
├── council/
├── nuwa/
├── planning-with-files/
├── baoyu-translate/
├── story-review/
├── hook-extractor/
├── darwin-skill/
├── marketing-copy/
├── last30days/
├── khazix/
├── tech-doc-style/
├── diagram-design/
├── prompt-master/
├── chinese-novelist/
├── youtube-script/
├── deep-research/
├── cangjie/
├── deep-paper-note/
├── translate-book/
├── teach/
├── tutor/
├── resume-skills/
├── zhangxuefeng/
├── obsidian-notes/
├── unlazy/
├── lenny-skills/
├── book-methods/
├── brainstorming/
└── eli5/
```

**额外依赖只有两个，按需**：

- `x-read`、`hot-radar`：只需沙箱自带 `python3` + `curl`，无需安装任何包
- `skillspector`：需要先装 NVIDIA 的 CLI —— `uv tool install --python 3.13 skillspector`
- `yuwen-publish-precheck`、`jrtt-title`：纯标准库（Python 3.10+），离线
- `humanizer`、`i-have-adhd`、`ui-ux-pro-max`：纯标准库，离线
- 第二批 10 个：`interview-prep`、`council`、`nuwa`、`planning-with-files`、`baoyu-translate`、`hook-extractor`、`darwin-skill`、`marketing-copy` 纯 Python 标准库；`story-review` 的体检脚本用 `node`（≥18，无第三方包）；`last30days` 只访问公开接口 hn.algolia.com 与 api.github.com（免 key）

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
- **第二批**：`last30days` 只读公开 API（HN Algolia、GitHub Search，免 key、限频）；`nuwa` 的可选 `download_subtitles.sh` 会调 `yt-dlp`（用户自己给链接才跑）；其余不发网络请求。全部经 skillspector `--no-llm` 扫描 + 人工读源码复核。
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
- **ASu-skills** — © 2026 Hisn00w · https://github.com/Hisn00w/ASu-skills · MIT
- **council-of-high-intelligence** — © 2026 nyk · https://github.com/0xNyk/council-of-high-intelligence · MIT
- **nuwa-skill** — © 2026 Huashu (花叔) · https://github.com/alchaincyf/nuwa-skill · MIT
- **planning-with-files** — © 2026 Ahmad Adi · https://github.com/OthmanAdi/planning-with-files · MIT
- **baoyu-skills** — © 2026 Jim Liu · https://github.com/JimLiu/baoyu-skills · MIT
- **oh-story** — © 2025-2026 oh-story-claudecode · https://github.com/zenstory-ai/oh-story · MIT
- **linkedin-skills** — © 2026 Sergey Bulaev · https://github.com/sergebulaev/linkedin-skills · MIT
- **darwin-skill** — © 2026 alchaincyf (花叔) · https://github.com/alchaincyf/darwin-skill · MIT
- **marketingskills** — © 2025 Corey Haines · https://github.com/coreyhaines31/marketingskills · MIT
- **last30days-skill** — © 2026 Matt Van Horn · https://github.com/mvanhorn/last30days-skill · MIT

- **第三批 · khazix** — © 各上游作者 · KKKKhazix · https://github.com/KKKKhazix/khazix-skills · MIT
- **第三批 · tech-doc-style** — © 各上游作者 · Fenng · https://github.com/Fenng/Tech-Doc-Style-Chinese · MIT
- **第三批 · diagram-design** — © 各上游作者 · cathrynlavery · https://github.com/cathrynlavery/diagram-design · MIT
- **第三批 · prompt-master** — © 各上游作者 · nidhinjs · https://github.com/nidhinjs/prompt-master · MIT
- **第三批 · chinese-novelist** — © 各上游作者 · PenglongHuang · https://github.com/PenglongHuang/chinese-novelist-skill · MIT
- **第三批 · youtube-script** — © 各上游作者 · Jakeschincariol · https://github.com/Jakeschincariol/youtube-agent-skill · MIT
- **第三批 · deep-research** — © 各上游作者 · Weizhena · https://github.com/Weizhena/Deep-Research-skills · MIT
- **第三批 · cangjie** — © 各上游作者 · kangarooking · https://github.com/kangarooking/cangjie-skill · MIT
- **第三批 · deep-paper-note** — © 各上游作者 · 917Dhj · https://github.com/917Dhj/DeepPaperNote · MIT
- **第三批 · translate-book** — © 各上游作者 · deusyu · https://github.com/deusyu/translate-book · MIT
- **第三批 · teach** — © 各上游作者 · Matt Pocock · https://github.com/mattpocock/skills · MIT
- **第三批 · tutor** — © 各上游作者 · bevibing · https://github.com/bevibing/tutor-skills · MIT
- **第三批 · resume-skills** — © 各上游作者 · Paramchoudhary · https://github.com/Paramchoudhary/ResumeSkills · MIT
- **第三批 · zhangxuefeng** — © 各上游作者 · alchaincyf (花叔) · https://github.com/alchaincyf/zhangxuefeng-skill · MIT
- **第三批 · obsidian-notes** — © 各上游作者 · Obsidian · https://github.com/obsidianmd/obsidian-skills · MIT
- **第三批 · unlazy** — © 各上游作者 · Leonxlnx · https://github.com/Leonxlnx/unlazy · MIT
- **第三批 · lenny-skills** — © 各上游作者 · RefoundAI · https://github.com/RefoundAI/lenny-skills · MIT
- **第三批 · book-methods** — © 各上游作者 · wondelai · https://github.com/wondelai/skills · MIT
- **第三批 · brainstorming** — © 各上游作者 · obra · https://github.com/obra/superpowers · MIT
- **第三批 · eli5** — © 各上游作者 · DreambigOu · https://github.com/DreambigOu/ELI5 · MIT

各独立仓库内都有 `LICENSE` 与 `NOTICE.md`（写明改动与版权归属）。

## 许可证

本索引文档以 MIT 许可证发布（见 `LICENSE`）。各技能的代码与文本遵循各自仓库里的许可证，版权归原作者与改造者所有。
