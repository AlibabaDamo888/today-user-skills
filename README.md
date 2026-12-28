# today-user-skills · 目录

把 GitHub 上 star 多、口碑好的通用 agent skill（也包括自己按 Muse / 推特清单手搓的），改造成 [Today](https://todayai.cn) 能直接用的本地技能。每一个都单独一个仓库、单独 clone、单独安装；保留原作者署名和上游许可证，只改「外壳」和运行方式。

本仓库只做总览索引，**88 个技能各有一个独立仓库**（不打包、不合仓）：第一批 8 个，第二批 10 个，第三批 20 个，第四批 50 个。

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

### 第四批（50 个，2026-12-28）

| 技能 | 独立仓库 | 改自 / 来源 | Star（2026-12-28） | 许可证 | 一句话 |
|---|---|---|---|---|---|
| `meeting-minutes` | [today-meeting-minutes](https://github.com/AlibabaDamo888/today-meeting-minutes) | [github/awesome-copilot](https://github.com/github/awesome-copilot) | 42,499 | MIT | 把 60 分钟以内内部会议的转录、记录或要点，整理成结构化会议纪要：结论先行、决定与待办分开… |
| `email-drafter` | [today-email-drafter](https://github.com/AlibabaDamo888/today-email-drafter) | [github/awesome-copilot](https://github.com/github/awesome-copilot) | 42,499 | MIT | 按收件人、目的和关系背景，起草或回复一封得体邮件；能参考你给的历史邮件样例贴近你的语气。 |
| `brag-brief` | [today-brag-brief](https://github.com/AlibabaDamo888/today-brag-brief) | [github/awesome-copilot](https://github.com/github/awesome-copilot) | 42,499 | MIT | 把零散的工作记录、提交记录或回忆整理成「行动 + 可验证结果 + 影响」格式的成果条目，可按… |
| `exam-ready` | [today-exam-ready](https://github.com/AlibabaDamo888/today-exam-ready) | [github/awesome-copilot](https://github.com/github/awesome-copilot) | 42,499 | MIT | 按考试大纲逐条从你给的材料里提炼可直接用于答题的内容，不解释全貌，不补材料以外的东西；有考试… |
| `excel-to-md` | [today-excel-to-md](https://github.com/AlibabaDamo888/today-excel-to-md) | [github/awesome-copilot](https://github.com/github/awesome-copilot) | 42,499 | MIT | 用自带 Python 脚本把 .xlsx 每个工作表转成 Markdown 文本，便于 AI… |
| `technical-job-search` | [today-technical-job-search](https://github.com/AlibabaDamo888/today-technical-job-search) | [github/awesome-copilot](https://github.com/github/awesome-copilot) | 42,499 | MIT | 技术岗求职中的五个离散任务：JD 分析、简历定向调整、求职信、offer 评估、跟进邮件；每… |
| `blog-post` | [today-blog-post](https://github.com/AlibabaDamo888/today-blog-post) | [github/awesome-copilot](https://github.com/github/awesome-copilot) | 42,499 | MIT | 把一个具体函数、脚本、类或工具写成一篇有作者声音的实操文章：用一个通用化的小例子走完全程，配… |
| `caption-qa` | [today-caption-qa](https://github.com/AlibabaDamo888/today-caption-qa) | [github/awesome-copilot](https://github.com/github/awesome-copilot) | 42,499 | MIT | 选对标准后逐条字幕量四项指标（CPS、每行字符数、行数、停留时长、间隔），输出不合格条目清单… |
| `daily-focus-board` | [today-daily-focus-board](https://github.com/AlibabaDamo888/today-daily-focus-board) | [github/awesome-copilot](https://github.com/github/awesome-copilot) | 42,499 | MIT | 从当天几件要事生成一张好看的 HTML 专注板（横项+可选计数目标），之后用户报告完成情况时… |
| `daily-prep` | [today-daily-prep](https://github.com/AlibabaDamo888/today-daily-prep) | [github/awesome-copilot](https://github.com/github/awesome-copilot) | 42,499 | MIT | 取明天（或指定日期）的日程/会议，合并相关待办与近期话题，产出一份可直接看的准备文件（Mar… |
| `linkedin-post` | [today-linkedin-post](https://github.com/AlibabaDamo888/today-linkedin-post) | [github/awesome-copilot](https://github.com/github/awesome-copilot) | 42,499 | MIT | 把草稿或素材排成一条适合 LinkedIn 信息流的纯文本帖子：钩子首行、短段分节、Unic… |
| `grammar-check` | [today-grammar-check](https://github.com/AlibabaDamo888/today-grammar-check) | [phuryn/pm-skills](https://github.com/phuryn/pm-skills) | 29,038 | MIT | 以文字编辑视角做「诊断式」校对：指出现有文本里的语法错、逻辑跳跃、衔接断层与歧义，逐条给最小… |
| `pre-mortem` | [today-pre-mortem](https://github.com/AlibabaDamo888/today-pre-mortem) | [phuryn/pm-skills](https://github.com/phuryn/pm-skills) | 29,038 | MIT | 对一份计划、产品或发布做「假设已失败」的结构化风险分析：列出失败原因、按可能性与杀伤力排序、… |
| `reading-retention-system` | [today-reading-retention-system](https://github.com/AlibabaDamo888/today-reading-retention-system) | [mohitagw15856/pm-claude-skills](https://github.com/mohitagw15856/pm-claude-skills) | 1,739 | MIT | 设计并当场执行「参与→抓取→提取→应用」的阅读留存系统：读前带 2–3 个问题，读中只记少数… |
| `study-notes-synthesizer` | [today-study-notes-synthesizer](https://github.com/AlibabaDamo888/today-study-notes-synthesizer) | [mohitagw15856/pm-claude-skills](https://github.com/mohitagw15856/pm-claude-skills) | 1,739 | MIT | 把乱的课程材料合成一份以「能回忆」为目标的学习稿：用文字讲清核心概念及其依赖、指出哪两个概念… |
| `language-learning-plan` | [today-language-learning-plan](https://github.com/AlibabaDamo888/today-language-learning-plan) | [mohitagw15856/pm-claude-skills](https://github.com/mohitagw15856/pm-claude-skills) | 1,739 | MIT | 围绕用途（旅行/日常对话/工作/考试）和起点，给一份分阶段的语言学习计划：先学最常用的 30… |
| `trip-planner` | [today-trip-planner](https://github.com/AlibabaDamo888/today-trip-planner) | [mohitagw15856/pm-claude-skills](https://github.com/mohitagw15856/pm-claude-skills) | 1,739 | MIT | 按真实节奏排一份可执行的行程：每天按区域聚集少折返、每天 2–4 个主项 + 留白、标需预约… |
| `meal-prep-os` | [today-meal-prep-os](https://github.com/AlibabaDamo888/today-meal-prep-os) | [mohitagw15856/pm-claude-skills](https://github.com/mohitagw15856/pm-claude-skills) | 1,739 | MIT | 从冰箱现有食材出发，设计一烘两火 90 分钟能做完的组件备餐：基础+蛋白+酱汁分装，工作日按… |
| `home-workout-builder` | [today-home-workout-builder](https://github.com/AlibabaDamo888/today-home-workout-builder) | [mohitagw15856/pm-claude-skills](https://github.com/mohitagw15856/pm-claude-skills) | 1,739 | MIT | 按「结构先于动作」的思路给一份可在家里执行的周计划：每个训练日完整（热身-主体-放松）、给替… |
| `sleep-reset-plan` | [today-sleep-reset-plan](https://github.com/AlibabaDamo888/today-sleep-reset-plan) | [mohitagw15856/pm-claude-skills](https://github.com/mohitagw15856/pm-claude-skills) | 1,739 | MIT | 按「好睡眠在白天建」的思路，先找出干扰（屏幕、咖啡因时点、作息飘、房间温度/光、压力），再给… |
| `habit-builder` | [today-habit-builder](https://github.com/AlibabaDamo888/today-habit-builder) | [mohitagw15856/pm-claude-skills](https://github.com/mohitagw15856/pm-claude-skills) | 1,739 | MIT | 用行为学方法设计一个具体习惯：极小起步版、时间地点与锚点、让好习惯更容易坏竞争更难、跟踪方式… |
| `budget-builder` | [today-budget-builder](https://github.com/AlibabaDamo888/today-budget-builder) | [mohitagw15856/pm-claude-skills](https://github.com/mohitagw15856/pm-claude-skills) | 1,739 | MIT | 从实际税后收入和已知道的固定/浮动支出出发，做一张接地气的月度预算：每类给合理数、结余或缺口… |
| `home-maintenance-calendar` | [today-home-maintenance-calendar](https://github.com/AlibabaDamo888/today-home-maintenance-calendar) | [mohitagw15856/pm-claude-skills](https://github.com/mohitagw15856/pm-claude-skills) | 1,739 | MIT | 为你的房型与气候定制一份按季度/月份的居家维护表：做什么、怎么做（一句）、多久一次、自己还是… |
| `gift-finder` | [today-gift-finder](https://github.com/AlibabaDamo888/today-gift-finder) | [mohitagw15856/pm-claude-skills](https://github.com/mohitagw15856/pm-claude-skills) | 1,739 | MIT | 基于对收件人的真实了解（性格、兴趣、最近的生活变化、共同的梗）给 3–5 个分层（心意/实用… |
| `journaling-prompts` | [today-journaling-prompts](https://github.com/AlibabaDamo888/today-journaling-prompts) | [mohitagw15856/pm-claude-skills](https://github.com/mohitagw15856/pm-claude-skills) | 1,739 | MIT | 给 5–8 个聚焦的日记题目（不是 50 个泛泛的问题），配套写多久、何时写、写完可以怎么用… |
| `email-triage` | [today-email-triage](https://github.com/AlibabaDamo888/today-email-triage) | [mohitagw15856/pm-claude-skills](https://github.com/mohitagw15856/pm-claude-skills) | 1,739 | MIT | 读取指定时间窗的收件，过滤掉通知/订阅/订单等噪音，只呈现「有人在等你」「要决策」「有时限」… |
| `decision-journal` | [today-decision-journal](https://github.com/AlibabaDamo888/today-decision-journal) | [mohitagw15856/pm-claude-skills](https://github.com/mohitagw15856/pm-claude-skills) | 1,739 | MIT | 在决定前预登记：把当时知道什么、有哪几个真选项、为什么选这个、给结果写概率与证伪条件；等结果… |
| `kami` | [today-kami](https://github.com/AlibabaDamo888/today-kami) | [tw93/Kami](https://github.com/tw93/Kami) | 12,902 | MIT | 用 Kami 的排版模板和版式规则，把 Markdown 内容排成衬线字体、暖色纸底、墨蓝点… |
| `social-card` | [today-social-card](https://github.com/AlibabaDamo888/today-social-card) | [op7418/guizang-social-card-skill](https://github.com/op7418/guizang-social-card-skill) | 8,689 | AGPL-3.0 | 按归藏的瑞士国际主义 / 杂志风设计系统，给一组 HTML 模板和设计规则，用来产出小红书、… |
| `wechat-review` | [today-wechat-review](https://github.com/AlibabaDamo888/today-wechat-review) | [aiworkskills/wechat-article-skills](https://github.com/aiworkskills/wechat-article-skills) | 821 | Apache-2.0 | 给公众号文章做发布前审查，按清单逐项过：红线词、错别字、标题党、AI 腔、结构和格式，最后给… |
| `blog-repurpose` | [today-blog-repurpose](https://github.com/AlibabaDamo888/today-blog-repurpose) | [AgriciDaniel/claude-blog](https://github.com/AgriciDaniel/claude-blog) | 3,249 | MIT | 把一个主稿（博客长文）拆成多个分发版本：短帖、邮件、摘要、要点、FAQ，每个版本按渠道调结构… |
| `answer-with-html` | [today-answer-with-html](https://github.com/AlibabaDamo888/today-answer-with-html) | [QingYunA/answer-me-with-html](https://github.com/QingYunA/answer-me-with-html) | 7,146 | MIT | 把复杂回答写成单文件 HTML 讲解页：结构、流程、对比、时间线、排名，配配色与暗色模式，离… |
| `xhs-carousel` | [today-xhs-carousel](https://github.com/AlibabaDamo888/today-xhs-carousel) | [helloianneo/ian-xhs-carousel](https://github.com/helloianneo/ian-xhs-carousel) | 378 | MIT | 把文章、笔记或想法拆成 5–9 页小红书 3:4 卡片：先出分镜表，再用 HTML/CSS … |
| `motion-design` | [today-motion-design](https://github.com/AlibabaDamo888/today-motion-design) | [LottieFiles/motion-design-skill](https://github.com/LottieFiles/motion-design-skill) | 5,199 | MIT | 动效设计判断层：先问这个动效服务什么目的（反馈 / 品牌 / 叙事），再给时长、缓动曲线、编… |
| `logo-design` | [today-logo-design](https://github.com/AlibabaDamo888/today-logo-design) | [kaankiziltug/logo-design-skill](https://github.com/kaankiziltug/logo-design-skill) | 10,131 | MIT | 按资深品牌设计师的工作流设计标志：先定一个清晰概念，用几何网格画 SVG，过 16px/单色… |
| `learn-from-materials` | [today-learn-from-materials](https://github.com/AlibabaDamo888/today-learn-from-materials) | [dmoshehun-prog/learn-from-materials](https://github.com/dmoshehun-prog/learn-from-materials) | 1,713 | MIT | 把一份长材料拆成可追溯的学习单元（原文定位 → 解释 → 关系 → 自测），再生成带出处标注… |
| `papermorph` | [today-papermorph](https://github.com/AlibabaDamo888/today-papermorph) | [DozenTwelve/Papermorph](https://github.com/DozenTwelve/Papermorph) | 3,518 | MIT | 把故事/书稿做成可运行的静态 HTML 交互书：纸偶风格的画面、翻页/滚动叙事、地图式时间线… |
| `english-resources` | [today-english-resources](https://github.com/AlibabaDamo888/today-english-resources) | [yvoronoy/awesome-english](https://github.com/yvoronoy/awesome-english) | 5,201 | CC0-1.0 | 把上游精选的英语学习资源清单按用途重排成一页导航：每个技能点给 2–3 个资源 + 每周练法。 |
| `excel-workflow` | [today-excel-workflow](https://github.com/AlibabaDamo888/today-excel-workflow) | [OpenSenseNova/SenseNova-Skills](https://github.com/OpenSenseNova/SenseNova-Skills) | 6,164 | MIT | 把 Excel/CSV 分析拆成串行步骤：读 → 看数据 → 清洗 → 筛选 → 统计 → … |
| `doc-to-markdown` | [today-doc-to-markdown](https://github.com/AlibabaDamo888/today-doc-to-markdown) | [daymade/claude-code-skills](https://github.com/daymade/claude-code-skills) | 1,583 | MIT | 把 Word/PDF/PPT/HTML 转成能直接用的 Markdown：转换后跑后处理（p… |
| `data-viz-discipline` | [today-data-viz-discipline](https://github.com/AlibabaDamo888/today-data-viz-discipline) | [daymade/claude-code-skills](https://github.com/daymade/claude-code-skills) | 1,583 | MIT | 图表设计前的判断层：先定结论与比较对象，再选图形、聚合方式、坐标轴、配色与标注；也用于评审已… |
| `photo-to-scanned-pdf` | [today-photo-to-scanned-pdf](https://github.com/AlibabaDamo888/today-photo-to-scanned-pdf) | [daymade/claude-code-skills](https://github.com/daymade/claude-code-skills) | 1,583 | MIT | 把手机拍的多页纸质文档（合同、收据、证书、手写笔记）处理成干净的 A4 扫描质 PDF，并可… |
| `fact-checker` | [today-fact-checker](https://github.com/AlibabaDamo888/today-fact-checker) | [daymade/claude-code-skills](https://github.com/daymade/claude-code-skills) | 1,583 | MIT | 把文稿拆成原子断言，按可核查性分类，逐条找证据并给「属实 / 存疑 / 错 / 无法核实」的… |
| `ai-job-search` | [today-ai-job-search](https://github.com/AlibabaDamo888/today-ai-job-search) | [ai-job-search-dev/ai-job-search](https://github.com/ai-job-search-dev/ai-job-search) | 77,264 | MIT | 从岗位描述出发：先评估是不是值得投，再改简历（对应 JD 关键词与证据）、写求职信、准备面试… |
| `geo-sleuth` | [today-geo-sleuth](https://github.com/AlibabaDamo888/today-geo-sleuth) | [Oldcircle/geo-sleuth](https://github.com/Oldcircle/geo-sleuth) | 9,128 | MIT | 给一张照片做「侦探」式推断：EXIF、OCR、反向搜图、路牌/车牌/文字/植被/建筑线索、日… |
| `task-observer` | [today-task-observer](https://github.com/AlibabaDamo888/today-task-observer) | [rebelytics/one-skill-to-rule-them-all](https://github.com/rebelytics/one-skill-to-rule-them-all) | 4,286 | CC-BY-4.0 | 每次多步任务里的纠正、重复做法、判断，先落成结构化的观察（编号、出处、类型），不立刻改技能；… |
| `memory-review` | [today-memory-review](https://github.com/AlibabaDamo888/today-memory-review) | [alirezarezvani/claude-skills](https://github.com/alirezarezvani/claude-skills) | 31,704 | MIT | 给记忆目录做体检：逐条看是否还成立、被用到的次数、有无冲突或重复；给出晋升 / 保留 / 合… |
| `subtitle-quote-image` | [today-subtitle-quote-image](https://github.com/AlibabaDamo888/today-subtitle-quote-image) | [chengyi-ai/native-subtitle-quote-image](https://github.com/chengyi-ai/native-subtitle-quote-image) | 3,066 | MIT | 给本地视频做字幕金句图：定位时间点 → 精确取帧 → 紧凑裁切 → 拼图 → 逐张质检；两种… |
| `huashu-design` | [today-huashu-design](https://github.com/AlibabaDamo888/today-huashu-design) | [alchaincyf/huashu-design](https://github.com/alchaincyf/huashu-design) | 32,936 | MIT | 先出三个风格方向的 HTML 初稿，用户选定后一口气做完：页面/幻灯片/图，做完跑体检（可读… |
| `weekly-review` | [today-weekly-review](https://github.com/AlibabaDamo888/today-weekly-review) | [alirezarezvani/claude-skills](https://github.com/alirezarezvani/claude-skills) | 31,704 | MIT | 按 David Allen 的周复盘三阶段走：清空收件箱与脑子、过行动清单与日历、再看创造性… |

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

```bash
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

# 第四批 50 个
git clone https://github.com/AlibabaDamo888/today-meeting-minutes.git ~/.today/skills/user/meeting-minutes
git clone https://github.com/AlibabaDamo888/today-email-drafter.git ~/.today/skills/user/email-drafter
git clone https://github.com/AlibabaDamo888/today-brag-brief.git ~/.today/skills/user/brag-brief
git clone https://github.com/AlibabaDamo888/today-exam-ready.git ~/.today/skills/user/exam-ready
git clone https://github.com/AlibabaDamo888/today-excel-to-md.git ~/.today/skills/user/excel-to-md
git clone https://github.com/AlibabaDamo888/today-technical-job-search.git ~/.today/skills/user/technical-job-search
git clone https://github.com/AlibabaDamo888/today-blog-post.git ~/.today/skills/user/blog-post
git clone https://github.com/AlibabaDamo888/today-caption-qa.git ~/.today/skills/user/caption-qa
git clone https://github.com/AlibabaDamo888/today-daily-focus-board.git ~/.today/skills/user/daily-focus-board
git clone https://github.com/AlibabaDamo888/today-daily-prep.git ~/.today/skills/user/daily-prep
git clone https://github.com/AlibabaDamo888/today-linkedin-post.git ~/.today/skills/user/linkedin-post
git clone https://github.com/AlibabaDamo888/today-grammar-check.git ~/.today/skills/user/grammar-check
git clone https://github.com/AlibabaDamo888/today-pre-mortem.git ~/.today/skills/user/pre-mortem
git clone https://github.com/AlibabaDamo888/today-reading-retention-system.git ~/.today/skills/user/reading-retention-system
git clone https://github.com/AlibabaDamo888/today-study-notes-synthesizer.git ~/.today/skills/user/study-notes-synthesizer
git clone https://github.com/AlibabaDamo888/today-language-learning-plan.git ~/.today/skills/user/language-learning-plan
git clone https://github.com/AlibabaDamo888/today-trip-planner.git ~/.today/skills/user/trip-planner
git clone https://github.com/AlibabaDamo888/today-meal-prep-os.git ~/.today/skills/user/meal-prep-os
git clone https://github.com/AlibabaDamo888/today-home-workout-builder.git ~/.today/skills/user/home-workout-builder
git clone https://github.com/AlibabaDamo888/today-sleep-reset-plan.git ~/.today/skills/user/sleep-reset-plan
git clone https://github.com/AlibabaDamo888/today-habit-builder.git ~/.today/skills/user/habit-builder
git clone https://github.com/AlibabaDamo888/today-budget-builder.git ~/.today/skills/user/budget-builder
git clone https://github.com/AlibabaDamo888/today-home-maintenance-calendar.git ~/.today/skills/user/home-maintenance-calendar
git clone https://github.com/AlibabaDamo888/today-gift-finder.git ~/.today/skills/user/gift-finder
git clone https://github.com/AlibabaDamo888/today-journaling-prompts.git ~/.today/skills/user/journaling-prompts
git clone https://github.com/AlibabaDamo888/today-email-triage.git ~/.today/skills/user/email-triage
git clone https://github.com/AlibabaDamo888/today-decision-journal.git ~/.today/skills/user/decision-journal
git clone https://github.com/AlibabaDamo888/today-kami.git ~/.today/skills/user/kami
git clone https://github.com/AlibabaDamo888/today-social-card.git ~/.today/skills/user/social-card
git clone https://github.com/AlibabaDamo888/today-wechat-review.git ~/.today/skills/user/wechat-review
git clone https://github.com/AlibabaDamo888/today-blog-repurpose.git ~/.today/skills/user/blog-repurpose
git clone https://github.com/AlibabaDamo888/today-answer-with-html.git ~/.today/skills/user/answer-with-html
git clone https://github.com/AlibabaDamo888/today-xhs-carousel.git ~/.today/skills/user/xhs-carousel
git clone https://github.com/AlibabaDamo888/today-motion-design.git ~/.today/skills/user/motion-design
git clone https://github.com/AlibabaDamo888/today-logo-design.git ~/.today/skills/user/logo-design
git clone https://github.com/AlibabaDamo888/today-learn-from-materials.git ~/.today/skills/user/learn-from-materials
git clone https://github.com/AlibabaDamo888/today-papermorph.git ~/.today/skills/user/papermorph
git clone https://github.com/AlibabaDamo888/today-english-resources.git ~/.today/skills/user/english-resources
git clone https://github.com/AlibabaDamo888/today-excel-workflow.git ~/.today/skills/user/excel-workflow
git clone https://github.com/AlibabaDamo888/today-doc-to-markdown.git ~/.today/skills/user/doc-to-markdown
git clone https://github.com/AlibabaDamo888/today-data-viz-discipline.git ~/.today/skills/user/data-viz-discipline
git clone https://github.com/AlibabaDamo888/today-photo-to-scanned-pdf.git ~/.today/skills/user/photo-to-scanned-pdf
git clone https://github.com/AlibabaDamo888/today-fact-checker.git ~/.today/skills/user/fact-checker
git clone https://github.com/AlibabaDamo888/today-ai-job-search.git ~/.today/skills/user/ai-job-search
git clone https://github.com/AlibabaDamo888/today-geo-sleuth.git ~/.today/skills/user/geo-sleuth
git clone https://github.com/AlibabaDamo888/today-task-observer.git ~/.today/skills/user/task-observer
git clone https://github.com/AlibabaDamo888/today-memory-review.git ~/.today/skills/user/memory-review
git clone https://github.com/AlibabaDamo888/today-subtitle-quote-image.git ~/.today/skills/user/subtitle-quote-image
git clone https://github.com/AlibabaDamo888/today-huashu-design.git ~/.today/skills/user/huashu-design
git clone https://github.com/AlibabaDamo888/today-weekly-review.git ~/.today/skills/user/weekly-review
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
├── eli5/
├── meeting-minutes/
├── email-drafter/
├── brag-brief/
├── exam-ready/
├── excel-to-md/
├── technical-job-search/
├── blog-post/
├── caption-qa/
├── daily-focus-board/
├── daily-prep/
├── linkedin-post/
├── grammar-check/
├── pre-mortem/
├── reading-retention-system/
├── study-notes-synthesizer/
├── language-learning-plan/
├── trip-planner/
├── meal-prep-os/
├── home-workout-builder/
├── sleep-reset-plan/
├── habit-builder/
├── budget-builder/
├── home-maintenance-calendar/
├── gift-finder/
├── journaling-prompts/
├── email-triage/
├── decision-journal/
├── kami/
├── social-card/
├── wechat-review/
├── blog-repurpose/
├── answer-with-html/
├── xhs-carousel/
├── motion-design/
├── logo-design/
├── learn-from-materials/
├── papermorph/
├── english-resources/
├── excel-workflow/
├── doc-to-markdown/
├── data-viz-discipline/
├── photo-to-scanned-pdf/
├── fact-checker/
├── ai-job-search/
├── geo-sleuth/
├── task-observer/
├── memory-review/
├── subtitle-quote-image/
├── huashu-design/
└── weekly-review/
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
- **第四批 50 个**：36 个纯提示词（其中 2 个配 HTML 母版，不跑脚本）+ 1 个 HTML 模板，都不联网；其余 13 个只带本地 Python/Node 脚本（排版、体检、字幕检查、表格转换、SVG 打分等），只读写本机文件。会外联 / 读凭据 / 读环境变量的上游脚本一律删掉（如 huashu-design 的云端 TTS、生图、抓图、字体内联、环境探测，kami 的抓品牌页与联网查更新，subtitle-quote-image 的查更新，answer-with-html 的命令脚本），纯联网型上游（social-card）只留规范文档不搬脚本。50 个全部经 skillspector `--no-llm` 扫描，23 个有命中的逐条人工读源码判定为文档文本误报或设计内能力，结论写在各仓库 README 与第四批说明 md。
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


- **第四批 · meeting-minutes** — © 各上游作者 · github · https://github.com/github/awesome-copilot · MIT
- **第四批 · email-drafter** — © 各上游作者 · github · https://github.com/github/awesome-copilot · MIT
- **第四批 · brag-brief** — © 各上游作者 · github · https://github.com/github/awesome-copilot · MIT
- **第四批 · exam-ready** — © 各上游作者 · github · https://github.com/github/awesome-copilot · MIT
- **第四批 · excel-to-md** — © 各上游作者 · github · https://github.com/github/awesome-copilot · MIT
- **第四批 · technical-job-search** — © 各上游作者 · github · https://github.com/github/awesome-copilot · MIT
- **第四批 · blog-post** — © 各上游作者 · github · https://github.com/github/awesome-copilot · MIT
- **第四批 · caption-qa** — © 各上游作者 · github · https://github.com/github/awesome-copilot · MIT
- **第四批 · daily-focus-board** — © 各上游作者 · github · https://github.com/github/awesome-copilot · MIT
- **第四批 · daily-prep** — © 各上游作者 · github · https://github.com/github/awesome-copilot · MIT
- **第四批 · linkedin-post** — © 各上游作者 · github · https://github.com/github/awesome-copilot · MIT
- **第四批 · grammar-check** — © 各上游作者 · phuryn · https://github.com/phuryn/pm-skills · MIT
- **第四批 · pre-mortem** — © 各上游作者 · phuryn · https://github.com/phuryn/pm-skills · MIT
- **第四批 · reading-retention-system** — © 各上游作者 · mohitagw15856 · https://github.com/mohitagw15856/pm-claude-skills · MIT
- **第四批 · study-notes-synthesizer** — © 各上游作者 · mohitagw15856 · https://github.com/mohitagw15856/pm-claude-skills · MIT
- **第四批 · language-learning-plan** — © 各上游作者 · mohitagw15856 · https://github.com/mohitagw15856/pm-claude-skills · MIT
- **第四批 · trip-planner** — © 各上游作者 · mohitagw15856 · https://github.com/mohitagw15856/pm-claude-skills · MIT
- **第四批 · meal-prep-os** — © 各上游作者 · mohitagw15856 · https://github.com/mohitagw15856/pm-claude-skills · MIT
- **第四批 · home-workout-builder** — © 各上游作者 · mohitagw15856 · https://github.com/mohitagw15856/pm-claude-skills · MIT
- **第四批 · sleep-reset-plan** — © 各上游作者 · mohitagw15856 · https://github.com/mohitagw15856/pm-claude-skills · MIT
- **第四批 · habit-builder** — © 各上游作者 · mohitagw15856 · https://github.com/mohitagw15856/pm-claude-skills · MIT
- **第四批 · budget-builder** — © 各上游作者 · mohitagw15856 · https://github.com/mohitagw15856/pm-claude-skills · MIT
- **第四批 · home-maintenance-calendar** — © 各上游作者 · mohitagw15856 · https://github.com/mohitagw15856/pm-claude-skills · MIT
- **第四批 · gift-finder** — © 各上游作者 · mohitagw15856 · https://github.com/mohitagw15856/pm-claude-skills · MIT
- **第四批 · journaling-prompts** — © 各上游作者 · mohitagw15856 · https://github.com/mohitagw15856/pm-claude-skills · MIT
- **第四批 · email-triage** — © 各上游作者 · mohitagw15856 · https://github.com/mohitagw15856/pm-claude-skills · MIT
- **第四批 · decision-journal** — © 各上游作者 · mohitagw15856 · https://github.com/mohitagw15856/pm-claude-skills · MIT
- **第四批 · kami** — © 各上游作者 · tw93 · https://github.com/tw93/Kami · MIT
- **第四批 · social-card** — © 各上游作者 · op7418 · https://github.com/op7418/guizang-social-card-skill · AGPL-3.0
- **第四批 · wechat-review** — © 各上游作者 · aiworkskills · https://github.com/aiworkskills/wechat-article-skills · Apache-2.0
- **第四批 · blog-repurpose** — © 各上游作者 · AgriciDaniel · https://github.com/AgriciDaniel/claude-blog · MIT
- **第四批 · answer-with-html** — © 各上游作者 · QingYunA · https://github.com/QingYunA/answer-me-with-html · MIT
- **第四批 · xhs-carousel** — © 各上游作者 · helloianneo · https://github.com/helloianneo/ian-xhs-carousel · MIT
- **第四批 · motion-design** — © 各上游作者 · LottieFiles · https://github.com/LottieFiles/motion-design-skill · MIT
- **第四批 · logo-design** — © 各上游作者 · kaankiziltug · https://github.com/kaankiziltug/logo-design-skill · MIT
- **第四批 · learn-from-materials** — © 各上游作者 · dmoshehun-prog · https://github.com/dmoshehun-prog/learn-from-materials · MIT
- **第四批 · papermorph** — © 各上游作者 · DozenTwelve · https://github.com/DozenTwelve/Papermorph · MIT
- **第四批 · english-resources** — © 各上游作者 · yvoronoy · https://github.com/yvoronoy/awesome-english · CC0-1.0
- **第四批 · excel-workflow** — © 各上游作者 · OpenSenseNova · https://github.com/OpenSenseNova/SenseNova-Skills · MIT
- **第四批 · doc-to-markdown** — © 各上游作者 · daymade · https://github.com/daymade/claude-code-skills · MIT
- **第四批 · data-viz-discipline** — © 各上游作者 · daymade · https://github.com/daymade/claude-code-skills · MIT
- **第四批 · photo-to-scanned-pdf** — © 各上游作者 · daymade · https://github.com/daymade/claude-code-skills · MIT
- **第四批 · fact-checker** — © 各上游作者 · daymade · https://github.com/daymade/claude-code-skills · MIT
- **第四批 · ai-job-search** — © 各上游作者 · ai-job-search-dev · https://github.com/ai-job-search-dev/ai-job-search · MIT
- **第四批 · geo-sleuth** — © 各上游作者 · Oldcircle · https://github.com/Oldcircle/geo-sleuth · MIT
- **第四批 · task-observer** — © 各上游作者 · rebelytics · https://github.com/rebelytics/one-skill-to-rule-them-all · CC-BY-4.0
- **第四批 · memory-review** — © 各上游作者 · alirezarezvani · https://github.com/alirezarezvani/claude-skills · MIT
- **第四批 · subtitle-quote-image** — © 各上游作者 · chengyi-ai · https://github.com/chengyi-ai/native-subtitle-quote-image · MIT
- **第四批 · huashu-design** — © 各上游作者 · alchaincyf · https://github.com/alchaincyf/huashu-design · MIT
- **第四批 · weekly-review** — © 各上游作者 · alirezarezvani · https://github.com/alirezarezvani/claude-skills · MIT

各独立仓库内都有 `LICENSE` 与 `NOTICE.md`（写明改动与版权归属）。

## 许可证

本索引文档以 MIT 许可证发布（见 `LICENSE`）。各技能的代码与文本遵循各自仓库里的许可证，版权归原作者与改造者所有。
