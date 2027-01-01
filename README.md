# today-user-skills · 目录

把 GitHub 上 star 多、口碑好的通用 agent skill（也包括自己按 Muse / 推特清单手搓的），改造成 [Today](https://todayai.cn) 能直接用的本地技能。每一个都单独一个仓库、单独 clone、单独安装；保留原作者署名和上游许可证，只改「外壳」和运行方式。

本仓库只做总览索引，**277 个技能各有一个独立仓库**（不打包、不合仓）：第一批 8 个，第二批 10 个，第三批 20 个，第四批 50 个，第五批 100 个，第六批 84 个，第七批 2 个，第八批 3 个。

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

### 第五批（100 个，2026-12-29）

| 技能 | 独立仓库 | 改自 / 来源 | Star（2026-12-29） | 许可证 | 一句话 |
|---|---|---|---|---|---|
| `x-post-reader` | [today-x-post-reader](https://github.com/AlibabaDamo888/today-x-post-reader) | [escape9th/x-post-reader](https://github.com/escape9th/x-post-reader) | 368 | MIT | 只给一条 X/推特链接或帖子 ID，就能读出原帖全文、转评赞数据、长推串和回复；也能看 X … |
| `daily-60s` | [today-daily-60s](https://github.com/AlibabaDamo888/today-daily-60s) | [vikiboss/60s](https://github.com/vikiboss/60s) | 6,058 | MIT | 接 60s 免费公开接口：每日 60 秒读世界、微博/知乎/抖音热榜、油价金价汇率、天气、翻… |
| `yichen-research` | [today-yichen-research](https://github.com/AlibabaDamo888/today-yichen-research) | [mcncarl/yichen-research-skill](https://github.com/mcncarl/yichen-research-skill) | 287 | MIT | 六类调研的通用方法：竞品、产品、行业、品牌舆情、内容分析、用户研究。先定义问题→拆维度→找公… |
| `nature-writing` | [today-nature-writing](https://github.com/AlibabaDamo888/today-nature-writing) | [Yuan1z0825/nature-skills](https://github.com/Yuan1z0825/nature-skills) | 58,491 | Apache-2.0 | 按作者已有证据起草或重构论文：章节、论证、首投材料；没有证据的部分它会追问而不是编。 |
| `nature-polishing` | [today-nature-polishing](https://github.com/AlibabaDamo888/today-nature-polishing) | [Yuan1z0825/nature-skills](https://github.com/Yuan1z0825/nature-skills) | 58,491 | Apache-2.0 | 只改语言不动事实：学术英文润色、学术翻译、压篇幅、顺手修 LaTeX 排版问题。 |
| `nature-reader` | [today-nature-reader](https://github.com/AlibabaDamo888/today-nature-reader) | [Yuan1z0825/nature-skills](https://github.com/Yuan1z0825/nature-skills) | 58,491 | Apache-2.0 | 把一篇论文做成中英对照精读：段落对齐、图表、公式都在位，可按需只讲某一段或答一个问题。 |
| `nature-citation` | [today-nature-citation](https://github.com/AlibabaDamo888/today-nature-citation) | [Yuan1z0825/nature-skills](https://github.com/Yuan1z0825/nature-skills) | 58,491 | Apache-2.0 | 为文稿里的具体主张找 Nature/CNS 系文献支撑，做成「主张 → 来源」表，可导出到文… |
| `nature-paper-xray` | [today-nature-paper-xray](https://github.com/AlibabaDamo888/today-nature-paper-xray) | [Yuan1z0825/nature-skills](https://github.com/Yuan1z0825/nature-skills) | 58,491 | Apache-2.0 | 精读单篇论文到「作者当初怎么走到这一步」：还原起点、赌注、关键设计，分清承重结构和装饰。 |
| `nature-paper2ppt` | [today-nature-paper2ppt](https://github.com/AlibabaDamo888/today-nature-paper2ppt) | [Yuan1z0825/nature-skills](https://github.com/Yuan1z0825/nature-skills) | 58,491 | Apache-2.0 | 把论文或读书笔记做成中文组会/文献汇报 PPTX：带原文图、演讲备注、故事线。 |
| `nature-proposal-writer` | [today-nature-proposal-writer](https://github.com/AlibabaDamo888/today-nature-proposal-writer) | [Yuan1z0825/nature-skills](https://github.com/Yuan1z0825/nature-skills) | 58,491 | Apache-2.0 | 写/改/审研究计划、开题报告、基金申请书：按资助机构的逻辑组织目标、意义、方法、可行性与风险。 |
| `nature-reviewer` | [today-nature-reviewer](https://github.com/AlibabaDamo888/today-nature-reviewer) | [Yuan1z0825/nature-skills](https://github.com/Yuan1z0825/nature-skills) | 58,491 | Apache-2.0 | 以审稿人视角做投稿前自审：意义、有效性、主要与次要意见，并给出该给的分级。 |
| `nature-response` | [today-nature-response](https://github.com/AlibabaDamo888/today-nature-response) | [Yuan1z0825/nature-skills](https://github.com/Yuan1z0825/nature-skills) | 58,491 | Apache-2.0 | 写/审/改审稿回复：逐点回复、返修信、标注修改稿；对每条意见给「承认问题→做了什么→证据在哪」。 |
| `nature-figure` | [today-nature-figure](https://github.com/AlibabaDamo888/today-nature-figure) | [Yuan1z0825/nature-skills](https://github.com/Yuan1z0825/nature-skills) | 58,491 | Apache-2.0 | 论文配图：用 Python/R 画多面板图、封面图，调字号/配色/分辨率到投稿级，可复用上游… |
| `nature-statistics` | [today-nature-statistics](https://github.com/AlibabaDamo888/today-nature-statistics) | [Yuan1z0825/nature-skills](https://github.com/Yuan1z0825/nature-skills) | 58,491 | Apache-2.0 | 审稿级统计审查：实验单元、重复、不确定度、检验选择、图注里的统计写法，逐条挑错并给改法。 |
| `nature-literature-pipeline` | [today-nature-literature-pipeline](https://github.com/AlibabaDamo888/today-nature-literature-pipeline) | [Yuan1z0825/nature-skills](https://github.com/Yuan1z0825/nature-skills) | 58,491 | Apache-2.0 | 自动文献发现流水线：多源检索→六维打分→精读→格式化投递→归档；可配每日定时跑。 |
| `nature-experiment-log` | [today-nature-experiment-log](https://github.com/AlibabaDamo888/today-nature-experiment-log) | [Yuan1z0825/nature-skills](https://github.com/Yuan1z0825/nature-skills) | 58,491 | Apache-2.0 | 标准化实验日志：图片、语音、文字都能记，产出带 YAML frontmatter 的 Mar… |
| `literature-review` | [today-literature-review](https://github.com/AlibabaDamo888/today-literature-review) | [K-Dense-AI/scientific-agent-skills](https://github.com/K-Dense-AI/scientific-agent-skills) | 61,987 | MIT | 系统/范围/叙述式文献综述：用 PubMed、arXiv、bioRxiv、Semantic … |
| `paper-lookup` | [today-paper-lookup](https://github.com/AlibabaDamo888/today-paper-lookup) | [K-Dense-AI/scientific-agent-skills](https://github.com/K-Dense-AI/scientific-agent-skills) | 61,987 | MIT | 多源查论文：跨 18 个学术源（PubMed、Europe PMC、arXiv、bioRxi… |
| `scientific-writing` | [today-scientific-writing](https://github.com/AlibabaDamo888/today-scientific-writing) | [K-Dense-AI/scientific-agent-skills](https://github.com/K-Dense-AI/scientific-agent-skills) | 61,987 | MIT | 写/改/审科研稿件与报告：每条主张挂证据来源，对照报告规范（CONSORT/PRISMA/S… |
| `scholar-evaluation` | [today-scholar-evaluation](https://github.com/AlibabaDamo888/today-scholar-evaluation) | [K-Dense-AI/scientific-agent-skills](https://github.com/K-Dense-AI/scientific-agent-skills) | 61,987 | MIT | 按证据给学术作品做发展性评审：读方法论、证据与写作质量，按打分维度给分数和可操作改善意见（不… |
| `scientific-critical-thinking` | [today-scientific-critical-thinking](https://github.com/AlibabaDamo888/today-scientific-critical-thinking) | [K-Dense-AI/scientific-agent-skills](https://github.com/K-Dense-AI/scientific-agent-skills) | 61,987 | MIT | 科学审辨：拆实验设计是否成立、偏倚与混杂、统计解读、证据分级（GRADE /  Cochra… |
| `scientific-brainstorming` | [today-scientific-brainstorming](https://github.com/AlibabaDamo888/today-scientific-brainstorming) | [K-Dense-AI/scientific-agent-skills](https://github.com/K-Dense-AI/scientific-agent-skills) | 61,987 | MIT | 科研选题头脑风暴：先各自独立想→结构化讨论→显式列假定→比较评估→唱反调→留决策日志。 |
| `hypothesis-generation` | [today-hypothesis-generation](https://github.com/AlibabaDamo888/today-hypothesis-generation) | [K-Dense-AI/scientific-agent-skills](https://github.com/K-Dense-AI/scientific-agent-skills) | 61,987 | MIT | 把想不清的科研问题变成可检验假设：证据边界内的科学问题、竞争解释、因果/相关主张、判别实验与… |
| `market-research-reports` | [today-market-research-reports](https://github.com/AlibabaDamo888/today-market-research-reports) | [K-Dense-AI/scientific-agent-skills](https://github.com/K-Dense-AI/scientific-agent-skills) | 61,987 | MIT | 可追溯的市场研究报告：市场定义、客户证据、竞争格局、TAM/SAM/SOM 拆解、情景预测（… |
| `scientific-slides` | [today-scientific-slides](https://github.com/AlibabaDamo888/today-scientific-slides) | [K-Dense-AI/scientific-agent-skills](https://github.com/K-Dense-AI/scientific-agent-skills) | 61,987 | MIT | 做学术演讲/答辩/组会幻灯片：故事线、每页结构与讲稿时长（PPTX 由用户或本地上游工具生成）。 |
| `scientific-visualization` | [today-scientific-visualization](https://github.com/AlibabaDamo888/today-scientific-visualization) | [K-Dense-AI/scientific-agent-skills](https://github.com/K-Dense-AI/scientific-agent-skills) | 61,987 | MIT | 出版级科研图：Matplotlib/Seaborn/Plotly 规范（多面板、误差线、色盲… |
| `markdown-mermaid-writing` | [today-markdown-mermaid-writing](https://github.com/AlibabaDamo888/today-markdown-mermaid-writing) | [K-Dense-AI/scientific-agent-skills](https://github.com/K-Dense-AI/scientific-agent-skills) | 61,987 | MIT | 写学术味的 Markdown 文档并画 Mermaid 图：流程、关系、时间线、schema… |
| `venue-templates` | [today-venue-templates](https://github.com/AlibabaDamo888/today-venue-templates) | [K-Dense-AI/scientific-agent-skills](https://github.com/K-Dense-AI/scientific-agent-skills) | 61,987 | MIT | 按期刊/会议拿投稿格式要求：选模板、核当前作者指南、生成/修剪 LaTeX 脚手架、检查字数… |
| `research-grants` | [today-research-grants](https://github.com/AlibabaDamo888/today-research-grants) | [K-Dense-AI/scientific-agent-skills](https://github.com/K-Dense-AI/scientific-agent-skills) | 61,987 | MIT | 科研项目申请：按 NSF/NIH/DOE/DARPA/国科会等机构的评审要点写研究目标、方案… |
| `latex-posters` | [today-latex-posters](https://github.com/AlibabaDamo888/today-latex-posters) | [K-Dense-AI/scientific-agent-skills](https://github.com/K-Dense-AI/scientific-agent-skills) | 61,987 | MIT | LaTeX 学术海报：beamerposter/tikzposter/baposter 选型… |
| `pptx-posters` | [today-pptx-posters](https://github.com/AlibabaDamo888/today-pptx-posters) | [K-Dense-AI/scientific-agent-skills](https://github.com/K-Dense-AI/scientific-agent-skills) | 61,987 | MIT | 用 python-pptx 生成可编辑、无宏的学术/会议海报 PPTX，或审已有 PPT：排… |
| `trader-analyst` | [today-trader-analyst](https://github.com/AlibabaDamo888/today-trader-analyst) | [Jakeschincariol/day-trader-skill](https://github.com/Jakeschincariol/day-trader-skill) | 13,616 | MIT | 财报分析员：从 SEC EDGAR 读公司 10-Q/10-K 的 XBRL 数字（营收、毛… |
| `trader-news` | [today-trader-news](https://github.com/AlibabaDamo888/today-trader-news) | [Jakeschincariol/day-trader-skill](https://github.com/Jakeschincariol/day-trader-skill) | 13,616 | MIT | 个股新闻监控：按自选股抓 Yahoo Finance 标题 + SEC EDGAR 的 8-… |
| `trader-risk` | [today-trader-risk](https://github.com/AlibabaDamo888/today-trader-risk) | [Jakeschincariol/day-trader-skill](https://github.com/Jakeschincariol/day-trader-skill) | 13,616 | MIT | 风控经理：下单前用你自己的限额逐条核对一笔交易——必须有止损、止损处亏损 ≤ 单笔最大亏损、… |
| `trader-budget` | [today-trader-budget](https://github.com/AlibabaDamo888/today-trader-budget) | [Jakeschincariol/day-trader-skill](https://github.com/Jakeschincariol/day-trader-skill) | 13,616 | MIT | 仓位预算：按「单笔最大亏损、仓位上限、单笔最大金额、留足现金缓冲」四个天花板，算出最多能买几… |
| `trader-entry` | [today-trader-entry](https://github.com/AlibabaDamo888/today-trader-entry) | [Jakeschincariol/day-trader-skill](https://github.com/Jakeschincariol/day-trader-skill) | 13,616 | MIT | 入场计时器：用免费的 Yahoo 1 分钟/5 分钟 K 线建开盘区间（默认开盘 15 分钟… |
| `trader-exit` | [today-trader-exit](https://github.com/AlibabaDamo888/today-trader-exit) | [Jakeschincariol/day-trader-skill](https://github.com/Jakeschincariol/day-trader-skill) | 13,616 | MIT | 出场规划：进场前先定止损与目标。止损默认放开盘区间中点（也可区间低点/指定价/百分比/ATR… |
| `trader-alerts` | [today-trader-alerts](https://github.com/AlibabaDamo888/today-trader-alerts) | [Jakeschincariol/day-trader-skill](https://github.com/Jakeschincariol/day-trader-skill) | 13,616 | MIT | 价格提醒：由交易计划一次生成三条提醒（止损、目标、收盘前平仓），也能设上穿/下穿/涨跌幅报警… |
| `trader-scanner` | [today-trader-scanner](https://github.com/AlibabaDamo888/today-trader-scanner) | [Jakeschincariol/day-trader-skill](https://github.com/Jakeschincariol/day-trader-skill) | 13,616 | MIT | 图表扫描器：从 Nasdaq Trader 的股票清单出发，用 Yahoo 免费 K 线跑盘… |
| `trader-timemachine` | [today-trader-timemachine](https://github.com/AlibabaDamo888/today-trader-timemachine) | [Jakeschincariol/day-trader-skill](https://github.com/Jakeschincariol/day-trader-skill) | 13,616 | MIT | 交易时光机：用该股最近 60 天的 5 分钟 K 线，把一笔计划（入场/止损/目标）回放 1… |
| `trader-pelosi` | [today-trader-pelosi](https://github.com/AlibabaDamo888/today-trader-pelosi) | [Jakeschincariol/day-trader-skill](https://github.com/Jakeschincariol/day-trader-skill) | 13,616 | MIT | 议员持仓追踪：读美国众议院书记官公开的定期交易报告（PTR）PDF，转成结构化表格（谁、本人… |
| `us-stock-analysis` | [today-us-stock-analysis](https://github.com/AlibabaDamo888/today-us-stock-analysis) | [tradermonty/claude-trading-skills](https://github.com/tradermonty/claude-trading-skills) | 11,340 | MIT | 美股个股综合分析：基本面（财务指标、生意质量、估值）、技术面（指标、形态、支撑阻力）、同业对… |
| `market-news-analyst` | [today-market-news-analyst](https://github.com/AlibabaDamo888/today-market-news-analyst) | [tradermonty/claude-trading-skills](https://github.com/tradermonty/claude-trading-skills) | 11,340 | MIT | 市场大新闻分析：回看近 10 天影响市场的新闻（美联储/欧央行、通胀与就业数据、地缘、财报与… |
| `position-sizer` | [today-position-sizer](https://github.com/AlibabaDamo888/today-position-sizer) | [tradermonty/claude-trading-skills](https://github.com/tradermonty/claude-trading-skills) | 11,340 | MIT | 仓位计算器：按账户资金、入场价、止损价（或 ATR、胜率赔率）算能买几股、风险占比多少，含凯… |
| `options-strategy-advisor` | [today-options-strategy-advisor](https://github.com/AlibabaDamo888/today-options-strategy-advisor) | [tradermonty/claude-trading-skills](https://github.com/tradermonty/claude-trading-skills) | 11,340 | MIT | 期权策略顾问 + 模拟器：用 Black-Scholes 理论定价算 Greeks，模拟备兑… |
| `crypto-regime-analyzer` | [today-crypto-regime-analyzer](https://github.com/AlibabaDamo888/today-crypto-regime-analyzer) | [tradermonty/claude-trading-skills](https://github.com/tradermonty/claude-trading-skills) | 11,340 | MIT | 加密货币市场状态打分：用免费、免 key 的 CoinGecko + Binance 资金费… |
| `market-environment-analysis` | [today-market-environment-analysis](https://github.com/AlibabaDamo888/today-market-environment-analysis) | [tradermonty/claude-trading-skills](https://github.com/tradermonty/claude-trading-skills) | 11,340 | MIT | 全球市场环境扫描：美/欧/亚股市、外汇、商品、经济日历与风险偏好（risk-on / ris… |
| `trade-performance-coach` | [today-trade-performance-coach](https://github.com/AlibabaDamo888/today-trade-performance-coach) | [tradermonty/claude-trading-skills](https://github.com/tradermonty/claude-trading-skills) | 11,340 | MIT | 交易复盘教练：对已平仓交易做过程复盘——是否守规则、止损/仓位纪律、执行质量、行为模式（报复… |
| `trader-memory-core` | [today-trader-memory-core](https://github.com/AlibabaDamo888/today-trader-memory-core) | [tradermonty/claude-trading-skills](https://github.com/tradermonty/claude-trading-skills) | 11,340 | MIT | 交易论点账本：把每个想法从「筛选出来的候选」→「已建仓」→「已平仓」跟踪到底，记仓位与到期日… |
| `weekly-performance-digest` | [today-weekly-performance-digest](https://github.com/AlibabaDamo888/today-weekly-performance-digest) | [tradermonty/claude-trading-skills](https://github.com/tradermonty/claude-trading-skills) | 11,340 | MIT | 每周战绩速览：从 trader-memory-core 已平仓记录生成周报——胜率、期望值、… |
| `scenario-analyzer` | [today-scenario-analyzer](https://github.com/AlibabaDamo888/today-scenario-analyzer) | [tradermonty/claude-trading-skills](https://github.com/tradermonty/claude-trading-skills) | 11,340 | MIT | 新闻情景推演：拿一条新闻标题做 18 个月推演——一阶/二阶/三阶影响、受益与受损的行业和股… |
| `sector-analyst` | [today-sector-analyst](https://github.com/AlibabaDamo888/today-sector-analyst) | [tradermonty/claude-trading-skills](https://github.com/tradermonty/claude-trading-skills) | 11,340 | MIT | 板块轮动分析：从公开的板块上涨趋势 CSV 数据判断当前处于周期哪个阶段、哪些板块领涨/补跌… |
| `market-breadth-analyzer` | [today-market-breadth-analyzer](https://github.com/AlibabaDamo888/today-market-breadth-analyzer) | [tradermonty/claude-trading-skills](https://github.com/tradermonty/claude-trading-skills) | 11,340 | MIT | 市场广度体检：用公开 CSV 的涨跌家数、新高新低、站上均线比例等 6 个分项算 0–100… |
| `earnings-call-analysis` | [today-earnings-call-analysis](https://github.com/AlibabaDamo888/today-earnings-call-analysis) | [yennanliu/InvestSkill](https://github.com/yennanliu/InvestSkill) | 309 | MIT | 财报电话会分析：把一份财报电话会纪要（录音转写或你贴的文本）拆成「管理层口径 → 关键数字 … |
| `portfolio-review` | [today-portfolio-review](https://github.com/AlibabaDamo888/today-portfolio-review) | [yennanliu/InvestSkill](https://github.com/yennanliu/InvestSkill) | 309 | MIT | 投资组合体检：给一份持仓清单（代码、成本、仓位、理由），从集中度、行业暴露、相关性、盈亏结构… |
| `trade-postmortem` | [today-trade-postmortem](https://github.com/AlibabaDamo888/today-trade-postmortem) | [yennanliu/InvestSkill](https://github.com/yennanliu/InvestSkill) | 309 | MIT | 单笔交易复盘：把一笔已结束的交易从头到尾拆开——当时的信息、买入理由、风险回报、入场时机、执… |
| `stock-valuation` | [today-stock-valuation](https://github.com/AlibabaDamo888/today-stock-valuation) | [yennanliu/InvestSkill](https://github.com/yennanliu/InvestSkill) | 309 | MIT | 美股估值：用收入/利润/EPS 增速、利润率趋势、DCF 三层逻辑估一个合理区间——假设与敏… |
| `animation-principles` | [today-animation-principles](https://github.com/AlibabaDamo888/today-animation-principles) | [iart-ai/motion-skills](https://github.com/iart-ai/motion-skills) | 3,832 | MIT | 动画十二原则实操版：让动画不僵硬、不飘、不廉价——缓动曲线怎么选、时值多久、回弹/过冲加多少… |
| `motion-art-direction` | [today-motion-art-direction](https://github.com/AlibabaDamo888/today-motion-art-direction) | [iart-ai/motion-skills](https://github.com/iart-ai/motion-skills) | 3,832 | MIT | 动效美术指导：接一个视频/动效需求，定调性、节奏、动什么不动什么、镜头与转场语法，输出一份可… |
| `explainer-video` | [today-explainer-video](https://github.com/AlibabaDamo888/today-explainer-video) | [iart-ai/motion-skills](https://github.com/iart-ai/motion-skills) | 3,832 | MIT | N 秒解说视频：从一句话需求到可拍的脚本+分镜——钩子、痛点、怎么工作、证据、收尾，逐镜标时… |
| `chart-animation` | [today-chart-animation](https://github.com/AlibabaDamo888/today-chart-animation) | [iart-ai/motion-skills](https://github.com/iart-ai/motion-skills) | 3,832 | MIT | 图表动画：把一组数字（CSV/百分比/统计）做成动态数据视频——条形图、折线、数字计数、排名… |
| `lower-thirds` | [today-lower-thirds](https://github.com/AlibabaDamo888/today-lower-thirds) | [iart-ai/motion-skills](https://github.com/iart-ai/motion-skills) | 3,832 | MIT | 字幕条与电视包装：人名条、角标、订阅提醒、标题条这类叠加图形，逐帧用 JS 画在 canva… |
| `animated-infographic` | [today-animated-infographic](https://github.com/AlibabaDamo888/today-animated-infographic) | [iart-ai/motion-skills](https://github.com/iart-ai/motion-skills) | 3,832 | MIT | 动态信息图：图标 + 关键数字 + 连线，按顺序逐个出现，把一个观点排成一张会动的信息图（i… |
| `talking-head-b-roll` | [today-talking-head-b-roll](https://github.com/AlibabaDamo888/today-talking-head-b-roll) | [iart-ai/motion-skills](https://github.com/iart-ai/motion-skills) | 3,832 | MIT | 口播 B-roll：给一段口播视频，按转写逐句判断——哪里继续露脸、哪里叠图形、哪里全屏图形… |
| `javascript-animation` | [today-javascript-animation](https://github.com/AlibabaDamo888/today-javascript-animation) | [iart-ai/motion-skills](https://github.com/iart-ai/motion-skills) | 3,832 | MIT | 纯代码动画片：不用任何图片素材，每一帧都用 JS（Canvas/SVG/HTML）画出来——… |
| `stick-figure` | [today-stick-figure](https://github.com/AlibabaDamo888/today-stick-figure) | [artemnovitckii/claude-animation-skills](https://github.com/artemnovitckii/claude-animation-skills) | 4,229 | MIT | 火柴人解说短片（9:16 竖屏，30–45 秒）：由一个问题出发，用代码画一个亮色卡通世界—… |
| `map-route` | [today-map-route](https://github.com/AlibabaDamo888/today-map-route) | [artemnovitckii/claude-animation-skills](https://github.com/artemnovitckii/claude-animation-skills) | 4,229 | MIT | 3D 地图路线动画：白色小城市、彩色路线自己画出来、镜头跟着走、红图钉弹落、ETA 卡片倒数… |
| `graph` | [today-graph](https://github.com/AlibabaDamo888/today-graph) | [artemnovitckii/claude-animation-skills](https://github.com/artemnovitckii/claude-animation-skills) | 4,229 | MIT | 极简折线图动画（4 秒竖屏）：一条黑线自己画出来，大数字跟着线尖往上数，最后停在终值；可白底… |
| `breakdown` | [today-breakdown](https://github.com/AlibabaDamo888/today-breakdown) | [artemnovitckii/claude-animation-skills](https://github.com/artemnovitckii/claude-animation-skills) | 4,229 | MIT | 3D 爆炸图动画：一台手机/一个产品在深色背景上逐层拆开（玻璃、屏幕、中框、主板电池、后盖）… |
| `vox` | [today-vox](https://github.com/AlibabaDamo888/today-vox) | [artemnovitckii/claude-animation-skills](https://github.com/artemnovitckii/claude-animation-skills) | 4,229 | MIT | Vox 风剪纸拼贴解说镜头：真实桌面、折叠纸质地图、黑白半调剪报带白剪边、黄/红毛线、粗标签… |
| `minimalistic-graphics` | [today-minimalistic-graphics](https://github.com/AlibabaDamo888/today-minimalistic-graphics) | [artemnovitckii/claude-animation-skills](https://github.com/artemnovitckii/claude-animation-skills) | 4,229 | MIT | 极简黑白线稿动画：细线台阶一级级升起、小白点一级级跳上去，到顶后绕它画一圈轨道，再换成第二行… |
| `claude-drawing` | [today-claude-drawing](https://github.com/AlibabaDamo888/today-claude-drawing) | [cloveric/claude-drawing-skill](https://github.com/cloveric/claude-drawing-skill) | 795 | MIT | 用代码一笔一笔画图（不调用任何生图模型）：内置 83 种画风——水墨、水彩、油画、浮世绘、像… |
| `brand-identity` | [today-brand-identity](https://github.com/AlibabaDamo888/today-brand-identity) | [fatihaydost/brand-identity-skill](https://github.com/fatihaydost/brand-identity-skill) | 636 | MIT | 品牌视觉识别套件：从一个 brief 出发，把 logo、字体、配色成套做出来，并用脚本实测… |
| `founder-board` | [today-founder-board](https://github.com/AlibabaDamo888/today-founder-board) | [Jakeschincariol/founder-skill](https://github.com/Jakeschincariol/founder-skill) | 7,247 | MIT | 创业董事会：把你的生意点子摆到三位董事面前各评一遍——报价视角（Hormozi《$100M … |
| `founder-offer` | [today-founder-offer](https://github.com/AlibabaDamo888/today-founder-offer) | [Jakeschincariol/founder-skill](https://github.com/Jakeschincariol/founder-skill) | 7,247 | MIT | 把产品做成「无法拒绝的报价」：列出买家达成目标路上的每个障碍→每个障碍给一个方案→只留「便宜… |
| `founder-pricing` | [today-founder-pricing](https://github.com/AlibabaDamo888/today-founder-pricing) | [Jakeschincariol/founder-skill](https://github.com/Jakeschincariol/founder-skill) | 7,247 | MIT | 定价研究：用「太便宜 / 划算 / 偏贵 / 太贵」四个价格的 Van Westendorp… |
| `founder-cfo` | [today-founder-cfo](https://github.com/AlibabaDamo888/today-founder-cfo) | [Jakeschincariol/founder-skill](https://github.com/Jakeschincariol/founder-skill) | 7,247 | MIT | 创业 CFO：花钱前先算账——单件毛利、达量后的真利润、每天/每月的盈亏平衡点、第一年逐月现… |
| `founder-marketing` | [today-founder-marketing](https://github.com/AlibabaDamo888/today-founder-marketing) | [Jakeschincariol/founder-skill](https://github.com/Jakeschincariol/founder-skill) | 7,247 | MIT | 市场总监：把买家画像和竞品地图变成定位语、选对渠道、排出 30 天带日期的上线计划、写前 1… |
| `founder-plan` | [today-founder-plan](https://github.com/AlibabaDamo888/today-founder-plan) | [Jakeschincariol/founder-skill](https://github.com/Jakeschincariol/founder-skill) | 7,247 | MIT | 商业计划书汇总：把其他 founder 技能写下的结论（董事会裁定、竞品、买家面板、定价、报… |
| `founder-consumer` | [today-founder-consumer](https://github.com/AlibabaDamo888/today-founder-consumer) | [Jakeschincariol/founder-skill](https://github.com/Jakeschincariol/founder-skill) | 7,247 | MIT | 模拟买家面板：生成一批（默认 100 个，--quick 20 个）不同收入/年龄/消费习惯… |
| `li-audit` | [today-li-audit](https://github.com/AlibabaDamo888/today-li-audit) | [Jakeschincariol/linkedin-agent-skill](https://github.com/Jakeschincariol/linkedin-agent-skill) | 5,000 | MIT | LinkedIn 内容复盘：把你已发过的帖子和数据（曝光、互动、涨粉）拿来小结——哪类帖真的… |
| `li-profile` | [today-li-profile](https://github.com/AlibabaDamo888/today-li-profile) | [Jakeschincariol/linkedin-agent-skill](https://github.com/Jakeschincariol/linkedin-agent-skill) | 5,000 | MIT | LinkedIn 个人主页打分与改写：按 12 项评分表给 100 分制打分，逐项改写失分处… |
| `li-comment` | [today-li-comment](https://github.com/AlibabaDamo888/today-li-comment) | [Jakeschincariol/linkedin-agent-skill](https://github.com/Jakeschincariol/linkedin-agent-skill) | 5,000 | MIT | 写 LinkedIn 评论：别人帖子下留一条像「有观点的人」而不是机器人的评论——针对原文某… |
| `li-reply` | [today-li-reply](https://github.com/AlibabaDamo888/today-li-reply) | [Jakeschincariol/linkedin-agent-skill](https://github.com/Jakeschincariol/linkedin-agent-skill) | 5,000 | MIT | 回复自己帖下的评论：逐条拟回复，先分类「值得回 / 可以回 / 不必回」（潜客、同行、批评、… |
| `fluent-vocab` | [today-fluent-vocab](https://github.com/AlibabaDamo888/today-fluent-vocab) | [m98/fluent](https://github.com/m98/fluent) | 536 | MIT | Fluent 词汇闪卡：按间隔重复抽词、一题一答、每答即反馈（对/错、例句、下次复习时间），… |
| `fluent-speaking` | [today-fluent-speaking](https://github.com/AlibabaDamo888/today-fluent-speaking) | [m98/fluent](https://github.com/m98/fluent) | 536 | MIT | Fluent 打字对话练习：用目标语言跟你自由对话、角色扮演、表达观点——优先「能说清楚」而… |
| `fluent-reading` | [today-fluent-reading](https://github.com/AlibabaDamo888/today-fluent-reading) | [m98/fluent](https://github.com/m98/fluent) | 536 | MIT | Fluent 阅读理解练习：给你一篇略高于你水平的短文，然后按主旨、细节、词义推测、推断、正… |
| `fluent-progress` | [today-fluent-progress](https://github.com/AlibabaDamo888/today-fluent-progress) | [m98/fluent](https://github.com/m98/fluent) | 536 | MIT | Fluent 学习进度看板：读本地数据给统计——词汇掌握度、连续学习天数、练习次数、最强/最… |
| `fluent-review` | [today-fluent-review](https://github.com/AlibabaDamo888/today-fluent-review) | [m98/fluent](https://github.com/m98/fluent) | 536 | MIT | Fluent 今日复习队列：取出 SM-2 算法排到期的词与表达，逐条快问快答；忘了就重排，… |
| `kaogong-study-tracker` | [today-kaogong-study-tracker](https://github.com/AlibabaDamo888/today-kaogong-study-tracker) | [KaguraNanaga/kaogong-study-tracker](https://github.com/KaguraNanaga/kaogong-study-tracker) | 392 | MIT | 朱批录 · 考公备考追踪：汇报做题成绩（「今天判断推理错了 8 道」）就自动记错题、分错因、… |
| `blue-ocean-strategy` | [today-blue-ocean-strategy](https://github.com/AlibabaDamo888/today-blue-ocean-strategy) | [wondelai/skills](https://github.com/wondelai/skills) | 4,373 | MIT | 蓝海战略：当你陷在价格战里、或评估一个新市场时，用「战略画布」「四项行动（删减-减少-增加-… |
| `predictable-revenue` | [today-predictable-revenue](https://github.com/AlibabaDamo888/today-predictable-revenue) | [wondelai/skills](https://github.com/wondelai/skills) | 4,373 | MIT | 可预测收入（Predictable Revenue）：B2B 销售团队怎么分工——勘探与成交… |
| `one-page-marketing` | [today-one-page-marketing](https://github.com/AlibabaDamo888/today-one-page-marketing) | [wondelai/skills](https://github.com/wondelai/skills) | 4,373 | MIT | 一页纸营销计划：小生意也能写完——定位目标客户、写一句话卖点、选渠道、定跟进与转介绍；一张纸… |
| `37signals-way` | [today-37signals-way](https://github.com/AlibabaDamo888/today-37signals-way) | [wondelai/skills](https://github.com/wondelai/skills) | 4,373 | MIT | 37signals 做法：定死期限压缩范围（不是压工期）、砍功能、少开会、用固定时间盒替代冲… |
| `contagious` | [today-contagious](https://github.com/AlibabaDamo888/today-contagious) | [wondelai/skills](https://github.com/wondelai/skills) | 4,373 | MIT | 疯传染（Contagious）：一步步过「STEPPS」六原则——社交货币、诱因、情绪、公开… |
| `hooked-ux` | [today-hooked-ux](https://github.com/AlibabaDamo888/today-hooked-ux) | [wondelai/skills](https://github.com/wondelai/skills) | 4,373 | MIT | 上瘾模型（Hooked）：用「触发 → 行动 → 可变奖励 → 投入」四步设计习惯循环（通知… |
| `design-sprint` | [today-design-sprint](https://github.com/AlibabaDamo888/today-design-sprint) | [wondelai/skills](https://github.com/wondelai/skills) | 4,373 | MIT | 设计冲刺（Design Sprint）：一周五天——理解 → 草图 → 决定 → 做原型 →… |
| `lean-analytics` | [today-lean-analytics](https://github.com/AlibabaDamo888/today-lean-analytics) | [wondelai/skills](https://github.com/wondelai/skills) | 4,373 | MIT | 精益分析：给创业公司挑一个唯一的北极星指标、定合理目标、判断一个数是「好」还是「差」、审一张… |
| `monetizing-innovation` | [today-monetizing-innovation](https://github.com/AlibabaDamo888/today-monetizing-innovation) | [wondelai/skills](https://github.com/wondelai/skills) | 4,373 | MIT | 创新变现（定价与包装）：怎么给产品定价、怎么把功能分进套餐、免费试用还是免费版、怎么测客户到… |
| `book-to-skill` | [today-book-to-skill](https://github.com/AlibabaDamo888/today-book-to-skill) | [virgiliojr94/book-to-skill](https://github.com/virgiliojr94/book-to-skill) | 41,160 | MIT | 把一本书/一份文档（PDF、EPUB、DOCX、Markdown、TXT、HTML 等）拆成… |

### 第六批（84 个，2026-12-29）

| 技能 | 独立仓库 | 改自 / 来源 | Star（2026-12-29） | 许可证 | 一句话 |
|---|---|---|---|---|---|
| `code-review-and-quality` | [today-code-review-and-quality](https://github.com/AlibabaDamo888/today-code-review-and-quality) | [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills) | 127125 | MIT | 按五个维度（正确性、可读性、架构、安全、性能）审一遍代码改动，给出合并/打回的结论与具体修改… |
| `code-simplification` | [today-code-simplification](https://github.com/AlibabaDamo888/today-code-simplification) | [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills) | 127125 | MIT | 在不改变行为的前提下简化代码：去重复、削嵌套、起好名、删死代码，让代码好读好维护。 |
| `debugging-and-error-recovery` | [today-debugging-and-error-recovery](https://github.com/AlibabaDamo888/today-debugging-and-error-recovery) | [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills) | 127125 | MIT | 系统化找根因的调试流程：先止损保现场，再分诊、复现、缩小范围、验证修复，不靠猜。 |
| `planning-and-task-breakdown` | [today-planning-and-task-breakdown](https://github.com/AlibabaDamo888/today-planning-and-task-breakdown) | [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills) | 127125 | MIT | 把需求或规格拆成有顺序、有验收标准的小任务，每个任务小到能一口气做完并验证，还标出可并行的部分。 |
| `spec-driven-development` | [today-spec-driven-development](https://github.com/AlibabaDamo888/today-spec-driven-development) | [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills) | 127125 | MIT | 动代码之前先写规格：目标、技术栈、边界、成功标准、不做什么，写清了再开工，规格随改动更新。 |
| `documentation-and-adrs` | [today-documentation-and-adrs](https://github.com/AlibabaDamo888/today-documentation-and-adrs) | [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills) | 127125 | MIT | 写决策记录（ADR）和随代码走的文档：记录「为什么这么选」，并发现文档已经跟不上代码的地方。 |
| `security-and-hardening` | [today-security-and-hardening](https://github.com/AlibabaDamo888/today-security-and-hardening) | [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills) | 127125 | MIT | 写代码时顺手做安全加固：先画信任边界（外部输入、鉴权、数据、密钥），再按 OWASP 清单逐… |
| `performance-optimization` | [today-performance-optimization](https://github.com/AlibabaDamo888/today-performance-optimization) | [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills) | 127125 | MIT | 先测再优化：从前端 Core Web Vitals 到后端查询与数据库，按「测量→找瓶颈→改… |
| `animation-vocabulary` | [today-animation-vocabulary](https://github.com/AlibabaDamo888/today-animation-vocabulary) | [emilkowalski/skills](https://github.com/emilkowalski/skills) | 68902 | MIT | 把模糊的描述换成准确的动效术语（「弹出时弹一下」→ Pop in；「iOS 那种橡皮筋滚动」… |
| `apple-design` | [today-apple-design](https://github.com/AlibabaDamo888/today-apple-design) | [emilkowalski/skills](https://github.com/emilkowalski/skills) | 68902 | MIT | 把苹果的界面手感讲成网页能用的规则：跟手、可打断、弹簧、速度衔接、惯性投影、空间一致、材质与… |
| `choreograph` | [today-choreograph](https://github.com/AlibabaDamo888/today-choreograph) | [emilkowalski/skills](https://github.com/emilkowalski/skills) | 68902 | MIT | 多个元素一起动时怎么排：谁先动、重叠多少、谁不动，让一组动画读起来像一个连贯动作。 |
| `improve-animations` | [today-improve-animations](https://github.com/AlibabaDamo888/today-improve-animations) | [emilkowalski/skills](https://github.com/emilkowalski/skills) | 68902 | MIT | 审查并修已有动效：六个入口（review 评审 / audit 全站 / find 找问题 … |
| `fix-layout-shift` | [today-fix-layout-shift](https://github.com/AlibabaDamo888/today-fix-layout-shift) | [emilkowalski/skills](https://github.com/emilkowalski/skills) | 68902 | MIT | 专门治界面乱跳：字体图片数据晚到导致的内容跳动、按钮点了就跑、数字刷新时抖动、标签变长把别的… |
| `pick-ui-library` | [today-pick-ui-library](https://github.com/AlibabaDamo888/today-pick-ui-library) | [emilkowalski/skills](https://github.com/emilkowalski/skills) | 68902 | MIT | 前端小部件选库速查：toast、抽屉、命令面板、OTP 输入、数字动画、图表、虚拟列表、拖拽… |
| `ui-research` | [today-ui-research](https://github.com/AlibabaDamo888/today-ui-research) | [emilkowalski/skills](https://github.com/emilkowalski/skills) | 68902 | MIT | 做之前先调研：挑出把这个交互做得最好的产品/开源组件，测它怎么做（状态、键盘、动效、文案），… |
| `learn-taste` | [today-learn-taste](https://github.com/AlibabaDamo888/today-learn-taste) | [emilkowalski/skills](https://github.com/emilkowalski/skills) | 68902 | MIT | 把你在这次会话里的设计纠正沉淀成规则（带原因）写进 DESIGN.md、项目技能或 lint… |
| `waza-check` | [today-waza-check](https://github.com/AlibabaDamo888/today-waza-check) | [tw93/Waza](https://github.com/tw93/Waza) | 7777 | MIT | 发布前检查：读 diff / PR，查范围漂移、硬伤、测试与发布门禁，给通过或打回；带脚本（… |
| `waza-health` | [today-waza-health](https://github.com/AlibabaDamo888/today-waza-health) | [tw93/Waza](https://github.com/tw93/Waza) | 7777 | MIT | 体检 AI 编程环境：agent 配置（CLAUDE.md/AGENTS.md/rules）… |
| `waza-hunt` | [today-waza-hunt](https://github.com/AlibabaDamo888/today-waza-hunt) | [tw93/Waza](https://github.com/tw93/Waza) | 7777 | MIT | 先证明根因再修：用可复现的检查、探针与日志把「一句话能解释所有症状」的原因找出来。 |
| `waza-learn` | [today-waza-learn](https://github.com/AlibabaDamo888/today-waza-learn) | [tw93/Waza](https://github.com/tw93/Waza) | 7777 | MIT | 六阶段研究流程：从一堆来源到一个能发表的结果（心智模型、参考手册、文章或笔记）。支撑你的思考… |
| `waza-read` | [today-waza-read](https://github.com/AlibabaDamo888/today-waza-read) | [tw93/Waza](https://github.com/tw93/Waza) | 7777 | MIT | 把网页或 PDF 抓成干净的 Markdown 或摘要；自带本地抓取脚本（fetch.sh）… |
| `waza-think` | [today-waza-think](https://github.com/AlibabaDamo888/today-waza-think) | [tw93/Waza](https://github.com/tw93/Waza) | 7777 | MIT | 把粗糙想法变成可批准、可落地的方案：先研究再提案，过一遍简单性闸门，最后给实施交接；批准前不… |
| `waza-ui` | [today-waza-ui](https://github.com/AlibabaDamo888/today-waza-ui) | [tw93/Waza](https://github.com/tw93/Waza) | 7777 | MIT | 做有明确审美主张的界面：先锁方向再动手，以真实渲染截图为准做视觉打磨，不许一眼 AI 默认风。 |
| `waza-write` | [today-waza-write](https://github.com/AlibabaDamo888/today-waza-write) | [tw93/Waza](https://github.com/tw93/Waza) | 7777 | MIT | 中英文润色去 AI 味：保留原意与口吻，删表演式修辞，改标点（附标点检查脚本）。 |
| `short-drama-write` | [today-short-drama-write](https://github.com/AlibabaDamo888/today-short-drama-write) | [zenstory-ai/drama-skills](https://github.com/zenstory-ai/drama-skills) | 6380 | MIT | 写/改/格式化能拍的短剧与漫剧单集剧本：保留作者原文和口吻，按场次与对白格式产出，管去 AI… |
| `short-drama-storyboard` | [today-short-drama-storyboard](https://github.com/AlibabaDamo888/today-short-drama-storyboard) | [zenstory-ai/drama-skills](https://github.com/zenstory-ai/drama-skills) | 6380 | MIT | 把短剧剧本拆成分镜：切镜有依据、场面调度清楚，每个镜头带首帧/尾帧提示词。也可只草拟单场镜头。 |
| `short-drama-novel-analyze` | [today-short-drama-novel-analyze](https://github.com/AlibabaDamo888/today-short-drama-novel-analyze) | [zenstory-ai/drama-skills](https://github.com/zenstory-ai/drama-skills) | 6380 | MIT | 拆长篇小说、连载网文或多章原著：章节索引、改编价值评估、情节提取、爽点与人物成长线梳理、给分… |
| `short-drama-review` | [today-short-drama-review](https://github.com/AlibabaDamo888/today-short-drama-review) | [zenstory-ai/drama-skills](https://github.com/zenstory-ai/drama-skills) | 6380 | MIT | 独立审查短剧产出：原著拆解、大纲、剧本、视觉设定、提示词、分镜、剪辑单与素材成片，做跨场跨镜… |
| `short-drama-develop` | [today-short-drama-develop](https://github.com/AlibabaDamo888/today-short-drama-develop) | [zenstory-ai/drama-skills](https://github.com/zenstory-ai/drama-skills) | 6380 | MIT | 把短剧点子、梗概、拆好的原著或多集剧本整理成改编方案：立项简报、导演阐述、核心冲突设定、分集… |
| `effective-html` | [today-effective-html](https://github.com/AlibabaDamo888/today-effective-html) | [plannotator/effective-html](https://github.com/plannotator/effective-html) | 4511 | MIT | 做自包含单文件 HTML 的总入口：报告、讲解页、落地页、演示、小工具都行。先判类型→看对象… |
| `html-plan` | [today-html-plan](https://github.com/AlibabaDamo888/today-html-plan) | [plannotator/effective-html](https://github.com/plannotator/effective-html) | 4511 | MIT | 把现有材料（PRD、笔记、会议记录）做成清晰的 HTML 计划页：保留原文可追溯，理顺层级、… |
| `one-pager` | [today-one-pager](https://github.com/AlibabaDamo888/today-one-pager) | [plannotator/effective-html](https://github.com/plannotator/effective-html) | 4511 | MIT | 做给同事看的一页纸：一个想法早期征求反应，或工作复盘。读者是新手、只有一分钟：图大、字少，但… |
| `big-pics-little-words` | [today-big-pics-little-words](https://github.com/AlibabaDamo888/today-big-pics-little-words) | [plannotator/effective-html](https://github.com/plannotator/effective-html) | 4511 | MIT | 在图大、字少、还不丢关键细节的前提下，用 HTML 把正在聊的事讲清楚。最轻量的图解页面。 |
| `design-artifact` | [today-design-artifact](https://github.com/AlibabaDamo888/today-design-artifact) | [plannotator/effective-html](https://github.com/plannotator/effective-html) | 4511 | MIT | HTML 产出的设计底子：先给 brief 掂量分量，再定配色、字体搭配、版式、主题与暗色模… |
| `html-prototype` | [today-html-prototype](https://github.com/AlibabaDamo888/today-html-prototype) | [plannotator/effective-html](https://github.com/plannotator/effective-html) | 4511 | MIT | 做能点、能响应式的单文件 HTML 原型/高保真模型：从对话里推设计语言，选定一个可信场景，… |
| `html-wireframe` | [today-html-wireframe](https://github.com/AlibabaDamo888/today-html-wireframe) | [plannotator/effective-html](https://github.com/plannotator/effective-html) | 4511 | MIT | 低保真 HTML 线框：先验证信息层级、内容、导航、任务流与响应式结构，再谈视觉。故意保持粗… |
| `html-diagram` | [today-html-diagram](https://github.com/AlibabaDamo888/today-html-diagram) | [plannotator/effective-html](https://github.com/plannotator/effective-html) | 4511 | MIT | 用自包含 HTML 画图：选对模型（流程/拓扑/状态/层级/时间线/数量）与渲染方式（内联 … |
| `positioning-mapper` | [today-positioning-mapper](https://github.com/AlibabaDamo888/today-positioning-mapper) | [aaron-he-zhu/aaron-marketing-skills](https://github.com/aaron-he-zhu/aaron-marketing-skills) | 3330 | Apache-2.0 | 用 Dunford 定位画布理清定位：竞品替代方案（含「表格」和「现状」）、独特属性、价值链… |
| `ad-creative-builder` | [today-ad-creative-builder](https://github.com/AlibabaDamo888/today-ad-creative-builder) | [aaron-he-zhu/aaron-marketing-skills](https://github.com/aaron-he-zhu/aaron-marketing-skills) | 3330 | Apache-2.0 | 批量写广告素材：响应式搜索广告（RSA）标题/描述、钩子、卖点角度矩阵，并和落地页信息对齐。 |
| `offer-claims-registry` | [today-offer-claims-registry](https://github.com/AlibabaDamo888/today-offer-claims-registry) | [aaron-he-zhu/aaron-marketing-skills](https://github.com/aaron-he-zhu/aaron-marketing-skills) | 3330 | Apache-2.0 | 销售主张台账：把每条宣传说法、它的证据、必要披露、条款与复审日期记下来，并追踪当前在用的优惠… |
| `content-quality-auditor` | [today-content-quality-auditor](https://github.com/AlibabaDamo888/today-content-quality-auditor) | [aaron-he-zhu/aaron-marketing-skills](https://github.com/aaron-he-zhu/aaron-marketing-skills) | 3330 | Apache-2.0 | 内容质量与 E-E-A-T 审查：按 80 项 CORE-EEAT 清单逐项打分，查证据覆盖… |
| `brand-language-codifier` | [today-brand-language-codifier](https://github.com/AlibabaDamo888/today-brand-language-codifier) | [aaron-he-zhu/aaron-marketing-skills](https://github.com/aaron-he-zhu/aaron-marketing-skills) | 3330 | Apache-2.0 | 把品牌语调写成规范：语域、语气光谱、禁用词表、只取自品牌自己已发内容的示例，再加产品/功能/… |
| `story-bank-builder` | [today-story-bank-builder](https://github.com/AlibabaDamo888/today-story-bank-builder) | [aaron-he-zhu/aaron-marketing-skills](https://github.com/aaron-he-zhu/aaron-marketing-skills) | 3330 | Apache-2.0 | 建一个可复用的故事库：起源、创始人、客户、转变、证明故事，每条挂到主张台账编号和信息屋支柱，… |
| `message-house-builder` | [today-message-house-builder](https://github.com/AlibabaDamo888/today-message-house-builder) | [aaron-he-zhu/aaron-marketing-skills](https://github.com/aaron-he-zhu/aaron-marketing-skills) | 3330 | Apache-2.0 | 从定位画布搭信息屋：一句话定位、标语、三根价值支柱、分人群的证据点（标实测/用户提供/待补）… |
| `pricing-packaging-planner` | [today-pricing-packaging-planner](https://github.com/AlibabaDamo888/today-pricing-packaging-planner) | [aaron-he-zhu/aaron-marketing-skills](https://github.com/aaron-he-zhu/aaron-marketing-skills) | 3330 | Apache-2.0 | 发布定价与打包：档位结构与命名、价值-价格对应、早鸟/发布优惠阶梯（要有真实截止理由）、测试… |
| `launch-readiness-auditor` | [today-launch-readiness-auditor](https://github.com/AlibabaDamo888/today-launch-readiness-auditor) | [aaron-he-zhu/aaron-marketing-skills](https://github.com/aaron-he-zhu/aaron-marketing-skills) | 3330 | Apache-2.0 | 发布就绪审计：一次只跑一个 RAMP 剖面（发布前 / 执行中 / 发布后），按清单判定能不… |
| `short-video-scripter` | [today-short-video-scripter](https://github.com/AlibabaDamo888/today-short-video-scripter) | [aaron-he-zhu/aaron-marketing-skills](https://github.com/aaron-he-zhu/aaron-marketing-skills) | 3330 | Apache-2.0 | 写短视频口播脚本（抖音/视频号/TikTok/Reels/Shorts）：按留存闸门分秒节拍… |
| `social-calendar-builder` | [today-social-calendar-builder](https://github.com/AlibabaDamo888/today-social-calendar-builder) | [aaron-he-zhu/aaron-marketing-skills](https://github.com/aaron-he-zhu/aaron-marketing-skills) | 3330 | Apache-2.0 | 搭持续运营的社交发布日历：支柱配比（招牌/日常/互助）、各渠道固定时段与排队深度、批量制作流… |
| `voice-dossier-builder` | [today-voice-dossier-builder](https://github.com/AlibabaDamo888/today-voice-dossier-builder) | [aaron-he-zhu/aaron-marketing-skills](https://github.com/aaron-he-zhu/aaron-marketing-skills) | 3330 | Apache-2.0 | 从创始人/博主自己的内容里提炼说话方式：用约八成提取式访谈，产出分平台语气地图（含小红书/公… |
| `before-you-build` | [today-before-you-build](https://github.com/AlibabaDamo888/today-before-you-build) | [wshobson/agents](https://github.com/wshobson/agents) | 44205 | MIT | 动手做产品/功能前的风险审查：需求真不真、定位清不清、怎么赚钱、留不留得住、有无信任与合规坑… |
| `data-storytelling` | [today-data-storytelling](https://github.com/AlibabaDamo888/today-data-storytelling) | [wshobson/agents](https://github.com/wshobson/agents) | 44205 | MIT | 把数据讲成给决策者听的故事：结论先行、图表选型、对比语境、有说服力的结构，适合汇报和数据报告。 |
| `kpi-dashboard-design` | [today-kpi-dashboard-design](https://github.com/AlibabaDamo888/today-kpi-dashboard-design) | [wshobson/agents](https://github.com/wshobson/agents) | 44205 | MIT | 设计 KPI 看板：选指标（MRR、流失、LTV/CAC 等）、定层级与刷新频率、选图表、设… |
| `postmortem-writing` | [today-postmortem-writing](https://github.com/AlibabaDamo888/today-postmortem-writing) | [wshobson/agents](https://github.com/wshobson/agents) | 44205 | MIT | 写复盘/事故报告：对事不对人，时间线、根因分析、影响范围、补救动作与负责人期限。 |
| `prompt-engineering-patterns` | [today-prompt-engineering-patterns](https://github.com/AlibabaDamo888/today-prompt-engineering-patterns) | [wshobson/agents](https://github.com/wshobson/agents) | 44205 | MIT | 提示词工程模式库：结构化提示、少样本、思维链、输出格式约束、模板与评测。附带上游参考文档与脚… |
| `interaction-design` | [today-interaction-design](https://github.com/AlibabaDamo888/today-interaction-design) | [wshobson/agents](https://github.com/wshobson/agents) | 44205 | MIT | 微交互与动效设计：按钮/开关/加载/空态/错误反馈的过渡与状态，何时用多长、怎么做到无障碍。 |
| `responsive-design` | [today-responsive-design](https://github.com/AlibabaDamo888/today-responsive-design) | [wshobson/agents](https://github.com/wshobson/agents) | 44205 | MIT | 做响应式布局的现代做法：容器查询、流体字号（clamp）、CSS Grid、移动优先断点与组… |
| `visual-design-foundations` | [today-visual-design-foundations](https://github.com/AlibabaDamo888/today-visual-design-foundations) | [wshobson/agents](https://github.com/wshobson/agents) | 44205 | MIT | 视觉基础：排版、色彩理论、间距体系、图标原则，帮你建 design token 和风格规范。 |
| `nda-review` | [today-nda-review](https://github.com/AlibabaDamo888/today-nda-review) | [anthropics/claude-for-legal](https://github.com/anthropics/claude-for-legal) | 10348 | Apache-2.0 | 收进来的 NDA 快速分级：绿（常规可签）/ 黄（要点需律师看）/ 红（有阻断条款），只为省… |
| `vendor-agreement-review` | [today-vendor-agreement-review](https://github.com/AlibabaDamo888/today-vendor-agreement-review) | [anthropics/claude-for-legal](https://github.com/anthropics/claude-for-legal) | 10348 | Apache-2.0 | 按团队立场手册审供应商合同（MSA、服务协议、专业服务、SOW 等）：标偏差、评估风险、给具… |
| `saas-msa-review` | [today-saas-msa-review](https://github.com/AlibabaDamo888/today-saas-msa-review) | [anthropics/claude-for-legal](https://github.com/anthropics/claude-for-legal) | 10348 | Apache-2.0 | 专门审 SaaS/订阅协议：自动续约与取消窗口、涨价机制、数据导出与可迁移性、可用性 SLA… |
| `renewal-tracker` | [today-renewal-tracker](https://github.com/AlibabaDamo888/today-renewal-tracker) | [anthropics/claude-for-legal](https://github.com/anthropics/claude-for-legal) | 10348 | Apache-2.0 | 订阅续约台账：记下合同名、续约日、取消通知截止日（提前几天、自然日还是工作日），查近 90 … |
| `review-proposals` | [today-review-proposals](https://github.com/AlibabaDamo888/today-review-proposals) | [anthropics/claude-for-legal](https://github.com/anthropics/claude-for-legal) | 10348 | Apache-2.0 | 审 playbook 更新提案：把审合同时发现的新偏差做法逐条过（采纳/改/拒），采纳后再写… |
| `seo-audit` | [today-seo-audit](https://github.com/AlibabaDamo888/today-seo-audit) | [AgriciDaniel/claude-seo](https://github.com/AgriciDaniel/claude-seo) | 37138 | MIT | 整站 SEO 体检：抓取分析，给带评分的优先级报告（技术、内容、结构化数据等）。DataFo… |
| `seo-geo` | [today-seo-geo](https://github.com/AlibabaDamo888/today-seo-geo) | [AgriciDaniel/claude-seo](https://github.com/AgriciDaniel/claude-seo) | 37138 | MIT | 让内容被 AI 搜索（AI Overviews、ChatGPT、Perplexity 等）引… |
| `seo-cluster` | [today-seo-cluster](https://github.com/AlibabaDamo888/today-seo-cluster) | [AgriciDaniel/claude-seo](https://github.com/AgriciDaniel/claude-seo) | 37138 | MIT | 关键词聚类与内容架构：按搜索结果重叠度分簇，设计主从页（hub-and-spoke）和内链布… |
| `seo-content-brief` | [today-seo-content-brief](https://github.com/AlibabaDamo888/today-seo-content-brief) | [AgriciDaniel/claude-seo](https://github.com/AgriciDaniel/claude-seo) | 37138 | MIT | 写 SEO 内容简报：每节字数、关键词放置、H 标签与 meta 规则、要覆盖的问题、内链位… |
| `blog-orchestrator` | [today-blog-orchestrator](https://github.com/AlibabaDamo888/today-blog-orchestrator) | [AgriciDaniel/claude-blog](https://github.com/AgriciDaniel/claude-blog) | 3251 | MIT | 博客全流程总控：31 个子技能的路由表（写稿、改写、大纲、审稿、事实核查、schema、图表… |
| `blog-outline` | [today-blog-outline](https://github.com/AlibabaDamo888/today-blog-outline) | [AgriciDaniel/claude-blog](https://github.com/AgriciDaniel/claude-blog) | 3251 | MIT | 写博客大纲：H2/H3 层级、每节字数目标、竞品缺口、图表与图片插入位、可选 FAQ、内链区。 |
| `blog-factcheck` | [today-blog-factcheck](https://github.com/AlibabaDamo888/today-blog-factcheck) | [AgriciDaniel/claude-blog](https://github.com/AgriciDaniel/claude-blog) | 3251 | MIT | 核查文章里的统计数字和断言：抽 load-bearing 的主张，逐条打开引用来源看这个数是… |
| `blog-strategy` | [today-blog-strategy](https://github.com/AlibabaDamo888/today-blog-strategy) | [AgriciDaniel/claude-blog](https://github.com/AgriciDaniel/claude-blog) | 3251 | MIT | 博客内容战略：受众分群、3–5 根内容支柱与主从簇、竞争缺口、被 AI 引用机会地图、可量化… |
| `blog-style` | [today-blog-style](https://github.com/AlibabaDamo888/today-blog-style) | [AgriciDaniel/claude-blog](https://github.com/AgriciDaniel/claude-blog) | 3251 | MIT | 从你或客户写的 5–10 篇文章里量出写作习惯（句长、词汇、过渡词、常用说法），生成一份可复… |
| `backlink-audit` | [today-backlink-audit](https://github.com/AlibabaDamo888/today-backlink-audit) | [nowork-studio/notfair-plugin](https://github.com/nowork-studio/notfair-plugin) | 4457 | MIT | 外链体检：不用付费工具，默认吃 Google Search Console 的链接报告或你导… |
| `content-planner` | [today-content-planner](https://github.com/AlibabaDamo888/today-content-planner) | [nowork-studio/notfair-plugin](https://github.com/nowork-studio/notfair-plugin) | 4457 | MIT | 按 Search Console 数据排有日期的编辑日历：优先「差一点就上首页」的词、内容缺… |
| `ecommerce-seo` | [today-ecommerce-seo](https://github.com/AlibabaDamo888/today-ecommerce-seo) | [nowork-studio/notfair-plugin](https://github.com/nowork-studio/notfair-plugin) | 4457 | MIT | 电商站 SEO 体检：分类页/商品页（PLP/PDP）、筛选导航的抓取与重复内容坑、分页、变… |
| `geo-optimizer` | [today-geo-optimizer](https://github.com/AlibabaDamo888/today-geo-optimizer) | [nowork-studio/notfair-plugin](https://github.com/nowork-studio/notfair-plugin) | 4457 | MIT | AI 搜索可见度优化：查 ChatGPT/Claude/Perplexity/Gemini/… |
| `api-designer` | [today-api-designer](https://github.com/AlibabaDamo888/today-api-designer) | [Jeffallan/claude-skills](https://github.com/Jeffallan/claude-skills) | 12829 | MIT | 设计 REST/GraphQL API：资源建模、版本策略、分页、错误规范、幂等与限流，产出… |
| `architecture-designer` | [today-architecture-designer](https://github.com/AlibabaDamo888/today-architecture-designer) | [Jeffallan/claude-skills](https://github.com/Jeffallan/claude-skills) | 12829 | MIT | 高层系统架构设计：评审现有架构、做技术取舍、设计组件交互与扩展性，产出架构图与 ADR。 |
| `security-reviewer` | [today-security-reviewer](https://github.com/AlibabaDamo888/today-security-reviewer) | [Jeffallan/claude-skills](https://github.com/Jeffallan/claude-skills) | 12829 | MIT | 安全审查：对代码与配置找漏洞，按严重度出结构化报告（位置、风险、利用方式、修法），涵盖 OW… |
| `spec-miner` | [today-spec-miner](https://github.com/AlibabaDamo888/today-spec-miner) | [Jeffallan/claude-skills](https://github.com/Jeffallan/claude-skills) | 12829 | MIT | 反向工程：从没有文档的代码库里挖出规格与业务逻辑，画出模块依赖、生成 API 说明、找出隐藏… |
| `test-master` | [today-test-master](https://github.com/AlibabaDamo888/today-test-master) | [Jeffallan/claude-skills](https://github.com/Jeffallan/claude-skills) | 12829 | MIT | 测试总控：写单元/集成/E2E 测试、设计 mock 策略、看覆盖缺口、写测试计划与缺陷报告。 |
| `taste-copywriting` | [today-taste-copywriting](https://github.com/AlibabaDamo888/today-taste-copywriting) | [Leonxlnx/taste-skill](https://github.com/Leonxlnx/taste-skill) | 134464 | MIT | 写或改网站与界面文案（落地页、按钮、表单、错误提示、导航、仪表盘）：说人话、让人行动、事实精… |
| `design-taste-frontend` | [today-design-taste-frontend](https://github.com/AlibabaDamo888/today-design-taste-frontend) | [Leonxlnx/taste-skill](https://github.com/Leonxlnx/taste-skill) | 134464 | MIT | 做或评有辨识度的网站/落地页/产品页/仪表盘：按 brief 定艺术方向，配合普通语言文案与… |
| `impeccable` | [today-impeccable](https://github.com/AlibabaDamo888/today-impeccable) | [pbakaus/impeccable](https://github.com/pbakaus/impeccable) | 132013 | Apache-2.0 | 前端设计全套：设计、重设计、评审、审计、打磨、动效，覆盖网站/落地页/仪表盘/组件/设计系统… |
| `antialgorithm` | [today-antialgorithm](https://github.com/AlibabaDamo888/today-antialgorithm) | [mankidev/antialgorithm](https://github.com/mankidev/antialgorithm) | 2556 | MIT | 反「安全平均选择」：创作类选择没人指定时，逼自己避开 AI 第一反应的稳妥答案（想法、命名、… |

### 第七批（2 个，2026-12-31）

| 技能 | 独立仓库 | 改自 / 来源 | Star（2026-12-31） | 许可证 | 一句话 |
|---|---|---|---|---|---|
| `zhao-yang-mao` | [today-zhao-yang-mao](https://github.com/AlibabaDamo888/today-zhao-yang-mao) | [gyf2026/zhao-yang-mao](https://github.com/gyf2026/zhao-yang-mao) | 119 | MIT | 找羊毛 / 全网比价：查历史低价、券后到手价、免费试用、AI 免费额度、银行立减金；只读不下… |
| `resource-radar` | [today-resource-radar](https://github.com/AlibabaDamo888/today-resource-radar) | [ZiChuanLan/Resource-radar](https://github.com/ZiChuanLan/Resource-radar) | 6608 | MIT | 资源雷达：自托管福利聚合（116 源、AI 二审、获取方式分级）+ 零依赖 Bot API … |

> Star 数是 2026-12-28 当天在 GitHub 上看到的数字，会随时间变化。

### 第八批（3 个，2027-01-01）

| 技能 | 独立仓库 | 改自 / 来源 | Star（2027-01-01） | 许可证 | 一句话 |
|---|---|---|---|---|---|
| `svgdiagram` | [today-svgdiagram](https://github.com/AlibabaDamo888/today-svgdiagram) | [tonyzedginidze/svgdiagram](https://github.com/tonyzedginidze/svgdiagram) | 386 | AGPL-3.0-only | 本地渲染出版级 SVG 图解：1073 套模板，AI 写 JSON 内容，零 API key、零浏览器（生成物归用户） |
| `magic-scraper` | [today-magic-scraper](https://github.com/AlibabaDamo888/today-magic-scraper) | [Abomination81/magic-scraper](https://github.com/Abomination81/magic-scraper) | 658 | MIT | 本地 Python 网页抓取：CSS 选字段、翻页、断点续抓，输出 JSON + CSV |
| `moltskin-browser` | [today-moltskin-browser](https://github.com/AlibabaDamo888/today-moltskin-browser) | [yushui2022/Moltskin-Browser](https://github.com/yushui2022/Moltskin-Browser) | 3226 | MIT | 本机指纹浏览器中文说明：隔离配置、每窗代理、CLI/MCP 75 个工具（只含文档，不含二进制） |

### 自研 · 外贸独立站 GEO（2 个，2026-12-29）

这 2 个是本系列自研（原创，非上游搬运，不在上面批次计数内），GitHub 上同样各占一个独立仓库。

| 技能 | 独立仓库 | 改自 / 来源 | Star | 许可证 | 一句话 |
|---|---|---|---|---|---|
| `today-geo-global` | [today-geo-global](https://github.com/AlibabaDamo888/today-geo-global) | 原创（自研） | — | MIT | 外贸独立站 GEO 国外篇：输入域名 → 体检 → 中文报告与优化清单（ChatGPT/Google/Perplexity/Copilot/Claude 等爬虫 UA + 模板 + 体检脚本） |
| `today-geo-cn` | [today-geo-cn](https://github.com/AlibabaDamo888/today-geo-cn) | 原创（自研） | — | MIT | 外贸独立站 GEO 国内篇：同上，针对豆包/DeepSeek/元宝/混元/Kimi/文心/通义/夸克等收录机制与官方入口 |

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


```bash
# 第五批 100 个
git clone https://github.com/AlibabaDamo888/today-x-post-reader.git ~/.today/skills/user/x-post-reader
git clone https://github.com/AlibabaDamo888/today-daily-60s.git ~/.today/skills/user/daily-60s
git clone https://github.com/AlibabaDamo888/today-yichen-research.git ~/.today/skills/user/yichen-research
git clone https://github.com/AlibabaDamo888/today-nature-writing.git ~/.today/skills/user/nature-writing
git clone https://github.com/AlibabaDamo888/today-nature-polishing.git ~/.today/skills/user/nature-polishing
git clone https://github.com/AlibabaDamo888/today-nature-reader.git ~/.today/skills/user/nature-reader
git clone https://github.com/AlibabaDamo888/today-nature-citation.git ~/.today/skills/user/nature-citation
git clone https://github.com/AlibabaDamo888/today-nature-paper-xray.git ~/.today/skills/user/nature-paper-xray
git clone https://github.com/AlibabaDamo888/today-nature-paper2ppt.git ~/.today/skills/user/nature-paper2ppt
git clone https://github.com/AlibabaDamo888/today-nature-proposal-writer.git ~/.today/skills/user/nature-proposal-writer
git clone https://github.com/AlibabaDamo888/today-nature-reviewer.git ~/.today/skills/user/nature-reviewer
git clone https://github.com/AlibabaDamo888/today-nature-response.git ~/.today/skills/user/nature-response
git clone https://github.com/AlibabaDamo888/today-nature-figure.git ~/.today/skills/user/nature-figure
git clone https://github.com/AlibabaDamo888/today-nature-statistics.git ~/.today/skills/user/nature-statistics
git clone https://github.com/AlibabaDamo888/today-nature-literature-pipeline.git ~/.today/skills/user/nature-literature-pipeline
git clone https://github.com/AlibabaDamo888/today-nature-experiment-log.git ~/.today/skills/user/nature-experiment-log
git clone https://github.com/AlibabaDamo888/today-literature-review.git ~/.today/skills/user/literature-review
git clone https://github.com/AlibabaDamo888/today-paper-lookup.git ~/.today/skills/user/paper-lookup
git clone https://github.com/AlibabaDamo888/today-scientific-writing.git ~/.today/skills/user/scientific-writing
git clone https://github.com/AlibabaDamo888/today-scholar-evaluation.git ~/.today/skills/user/scholar-evaluation
git clone https://github.com/AlibabaDamo888/today-scientific-critical-thinking.git ~/.today/skills/user/scientific-critical-thinking
git clone https://github.com/AlibabaDamo888/today-scientific-brainstorming.git ~/.today/skills/user/scientific-brainstorming
git clone https://github.com/AlibabaDamo888/today-hypothesis-generation.git ~/.today/skills/user/hypothesis-generation
git clone https://github.com/AlibabaDamo888/today-market-research-reports.git ~/.today/skills/user/market-research-reports
git clone https://github.com/AlibabaDamo888/today-scientific-slides.git ~/.today/skills/user/scientific-slides
git clone https://github.com/AlibabaDamo888/today-scientific-visualization.git ~/.today/skills/user/scientific-visualization
git clone https://github.com/AlibabaDamo888/today-markdown-mermaid-writing.git ~/.today/skills/user/markdown-mermaid-writing
git clone https://github.com/AlibabaDamo888/today-venue-templates.git ~/.today/skills/user/venue-templates
git clone https://github.com/AlibabaDamo888/today-research-grants.git ~/.today/skills/user/research-grants
git clone https://github.com/AlibabaDamo888/today-latex-posters.git ~/.today/skills/user/latex-posters
git clone https://github.com/AlibabaDamo888/today-pptx-posters.git ~/.today/skills/user/pptx-posters
git clone https://github.com/AlibabaDamo888/today-trader-analyst.git ~/.today/skills/user/trader-analyst
git clone https://github.com/AlibabaDamo888/today-trader-news.git ~/.today/skills/user/trader-news
git clone https://github.com/AlibabaDamo888/today-trader-risk.git ~/.today/skills/user/trader-risk
git clone https://github.com/AlibabaDamo888/today-trader-budget.git ~/.today/skills/user/trader-budget
git clone https://github.com/AlibabaDamo888/today-trader-entry.git ~/.today/skills/user/trader-entry
git clone https://github.com/AlibabaDamo888/today-trader-exit.git ~/.today/skills/user/trader-exit
git clone https://github.com/AlibabaDamo888/today-trader-alerts.git ~/.today/skills/user/trader-alerts
git clone https://github.com/AlibabaDamo888/today-trader-scanner.git ~/.today/skills/user/trader-scanner
git clone https://github.com/AlibabaDamo888/today-trader-timemachine.git ~/.today/skills/user/trader-timemachine
git clone https://github.com/AlibabaDamo888/today-trader-pelosi.git ~/.today/skills/user/trader-pelosi
git clone https://github.com/AlibabaDamo888/today-us-stock-analysis.git ~/.today/skills/user/us-stock-analysis
git clone https://github.com/AlibabaDamo888/today-market-news-analyst.git ~/.today/skills/user/market-news-analyst
git clone https://github.com/AlibabaDamo888/today-position-sizer.git ~/.today/skills/user/position-sizer
git clone https://github.com/AlibabaDamo888/today-options-strategy-advisor.git ~/.today/skills/user/options-strategy-advisor
git clone https://github.com/AlibabaDamo888/today-crypto-regime-analyzer.git ~/.today/skills/user/crypto-regime-analyzer
git clone https://github.com/AlibabaDamo888/today-market-environment-analysis.git ~/.today/skills/user/market-environment-analysis
git clone https://github.com/AlibabaDamo888/today-trade-performance-coach.git ~/.today/skills/user/trade-performance-coach
git clone https://github.com/AlibabaDamo888/today-trader-memory-core.git ~/.today/skills/user/trader-memory-core
git clone https://github.com/AlibabaDamo888/today-weekly-performance-digest.git ~/.today/skills/user/weekly-performance-digest
git clone https://github.com/AlibabaDamo888/today-scenario-analyzer.git ~/.today/skills/user/scenario-analyzer
git clone https://github.com/AlibabaDamo888/today-sector-analyst.git ~/.today/skills/user/sector-analyst
git clone https://github.com/AlibabaDamo888/today-market-breadth-analyzer.git ~/.today/skills/user/market-breadth-analyzer
git clone https://github.com/AlibabaDamo888/today-earnings-call-analysis.git ~/.today/skills/user/earnings-call-analysis
git clone https://github.com/AlibabaDamo888/today-portfolio-review.git ~/.today/skills/user/portfolio-review
git clone https://github.com/AlibabaDamo888/today-trade-postmortem.git ~/.today/skills/user/trade-postmortem
git clone https://github.com/AlibabaDamo888/today-stock-valuation.git ~/.today/skills/user/stock-valuation
git clone https://github.com/AlibabaDamo888/today-animation-principles.git ~/.today/skills/user/animation-principles
git clone https://github.com/AlibabaDamo888/today-motion-art-direction.git ~/.today/skills/user/motion-art-direction
git clone https://github.com/AlibabaDamo888/today-explainer-video.git ~/.today/skills/user/explainer-video
git clone https://github.com/AlibabaDamo888/today-chart-animation.git ~/.today/skills/user/chart-animation
git clone https://github.com/AlibabaDamo888/today-lower-thirds.git ~/.today/skills/user/lower-thirds
git clone https://github.com/AlibabaDamo888/today-animated-infographic.git ~/.today/skills/user/animated-infographic
git clone https://github.com/AlibabaDamo888/today-talking-head-b-roll.git ~/.today/skills/user/talking-head-b-roll
git clone https://github.com/AlibabaDamo888/today-javascript-animation.git ~/.today/skills/user/javascript-animation
git clone https://github.com/AlibabaDamo888/today-stick-figure.git ~/.today/skills/user/stick-figure
git clone https://github.com/AlibabaDamo888/today-map-route.git ~/.today/skills/user/map-route
git clone https://github.com/AlibabaDamo888/today-graph.git ~/.today/skills/user/graph
git clone https://github.com/AlibabaDamo888/today-breakdown.git ~/.today/skills/user/breakdown
git clone https://github.com/AlibabaDamo888/today-vox.git ~/.today/skills/user/vox
git clone https://github.com/AlibabaDamo888/today-minimalistic-graphics.git ~/.today/skills/user/minimalistic-graphics
git clone https://github.com/AlibabaDamo888/today-claude-drawing.git ~/.today/skills/user/claude-drawing
git clone https://github.com/AlibabaDamo888/today-brand-identity.git ~/.today/skills/user/brand-identity
git clone https://github.com/AlibabaDamo888/today-founder-board.git ~/.today/skills/user/founder-board
git clone https://github.com/AlibabaDamo888/today-founder-offer.git ~/.today/skills/user/founder-offer
git clone https://github.com/AlibabaDamo888/today-founder-pricing.git ~/.today/skills/user/founder-pricing
git clone https://github.com/AlibabaDamo888/today-founder-cfo.git ~/.today/skills/user/founder-cfo
git clone https://github.com/AlibabaDamo888/today-founder-marketing.git ~/.today/skills/user/founder-marketing
git clone https://github.com/AlibabaDamo888/today-founder-plan.git ~/.today/skills/user/founder-plan
git clone https://github.com/AlibabaDamo888/today-founder-consumer.git ~/.today/skills/user/founder-consumer
git clone https://github.com/AlibabaDamo888/today-li-audit.git ~/.today/skills/user/li-audit
git clone https://github.com/AlibabaDamo888/today-li-profile.git ~/.today/skills/user/li-profile
git clone https://github.com/AlibabaDamo888/today-li-comment.git ~/.today/skills/user/li-comment
git clone https://github.com/AlibabaDamo888/today-li-reply.git ~/.today/skills/user/li-reply
git clone https://github.com/AlibabaDamo888/today-fluent-vocab.git ~/.today/skills/user/fluent-vocab
git clone https://github.com/AlibabaDamo888/today-fluent-speaking.git ~/.today/skills/user/fluent-speaking
git clone https://github.com/AlibabaDamo888/today-fluent-reading.git ~/.today/skills/user/fluent-reading
git clone https://github.com/AlibabaDamo888/today-fluent-progress.git ~/.today/skills/user/fluent-progress
git clone https://github.com/AlibabaDamo888/today-fluent-review.git ~/.today/skills/user/fluent-review
git clone https://github.com/AlibabaDamo888/today-kaogong-study-tracker.git ~/.today/skills/user/kaogong-study-tracker
git clone https://github.com/AlibabaDamo888/today-blue-ocean-strategy.git ~/.today/skills/user/blue-ocean-strategy
git clone https://github.com/AlibabaDamo888/today-predictable-revenue.git ~/.today/skills/user/predictable-revenue
git clone https://github.com/AlibabaDamo888/today-one-page-marketing.git ~/.today/skills/user/one-page-marketing
git clone https://github.com/AlibabaDamo888/today-37signals-way.git ~/.today/skills/user/37signals-way
git clone https://github.com/AlibabaDamo888/today-contagious.git ~/.today/skills/user/contagious
git clone https://github.com/AlibabaDamo888/today-hooked-ux.git ~/.today/skills/user/hooked-ux
git clone https://github.com/AlibabaDamo888/today-design-sprint.git ~/.today/skills/user/design-sprint
git clone https://github.com/AlibabaDamo888/today-lean-analytics.git ~/.today/skills/user/lean-analytics
git clone https://github.com/AlibabaDamo888/today-monetizing-innovation.git ~/.today/skills/user/monetizing-innovation
git clone https://github.com/AlibabaDamo888/today-book-to-skill.git ~/.today/skills/user/book-to-skill
```

```bash
# 自研 GEO 两个（2026-12-29）
git clone https://github.com/AlibabaDamo888/today-geo-global.git ~/.today/skills/user/today-geo-global
git clone https://github.com/AlibabaDamo888/today-geo-cn.git ~/.today/skills/user/today-geo-cn
```

```bash
# 第六批 84 个
git clone https://github.com/AlibabaDamo888/today-code-review-and-quality.git ~/.today/skills/user/code-review-and-quality
git clone https://github.com/AlibabaDamo888/today-code-simplification.git ~/.today/skills/user/code-simplification
git clone https://github.com/AlibabaDamo888/today-debugging-and-error-recovery.git ~/.today/skills/user/debugging-and-error-recovery
git clone https://github.com/AlibabaDamo888/today-planning-and-task-breakdown.git ~/.today/skills/user/planning-and-task-breakdown
git clone https://github.com/AlibabaDamo888/today-spec-driven-development.git ~/.today/skills/user/spec-driven-development
git clone https://github.com/AlibabaDamo888/today-documentation-and-adrs.git ~/.today/skills/user/documentation-and-adrs
git clone https://github.com/AlibabaDamo888/today-security-and-hardening.git ~/.today/skills/user/security-and-hardening
git clone https://github.com/AlibabaDamo888/today-performance-optimization.git ~/.today/skills/user/performance-optimization
git clone https://github.com/AlibabaDamo888/today-animation-vocabulary.git ~/.today/skills/user/animation-vocabulary
git clone https://github.com/AlibabaDamo888/today-apple-design.git ~/.today/skills/user/apple-design
git clone https://github.com/AlibabaDamo888/today-choreograph.git ~/.today/skills/user/choreograph
git clone https://github.com/AlibabaDamo888/today-improve-animations.git ~/.today/skills/user/improve-animations
git clone https://github.com/AlibabaDamo888/today-fix-layout-shift.git ~/.today/skills/user/fix-layout-shift
git clone https://github.com/AlibabaDamo888/today-pick-ui-library.git ~/.today/skills/user/pick-ui-library
git clone https://github.com/AlibabaDamo888/today-ui-research.git ~/.today/skills/user/ui-research
git clone https://github.com/AlibabaDamo888/today-learn-taste.git ~/.today/skills/user/learn-taste
git clone https://github.com/AlibabaDamo888/today-waza-check.git ~/.today/skills/user/waza-check
git clone https://github.com/AlibabaDamo888/today-waza-health.git ~/.today/skills/user/waza-health
git clone https://github.com/AlibabaDamo888/today-waza-hunt.git ~/.today/skills/user/waza-hunt
git clone https://github.com/AlibabaDamo888/today-waza-learn.git ~/.today/skills/user/waza-learn
git clone https://github.com/AlibabaDamo888/today-waza-read.git ~/.today/skills/user/waza-read
git clone https://github.com/AlibabaDamo888/today-waza-think.git ~/.today/skills/user/waza-think
git clone https://github.com/AlibabaDamo888/today-waza-ui.git ~/.today/skills/user/waza-ui
git clone https://github.com/AlibabaDamo888/today-waza-write.git ~/.today/skills/user/waza-write
git clone https://github.com/AlibabaDamo888/today-short-drama-write.git ~/.today/skills/user/short-drama-write
git clone https://github.com/AlibabaDamo888/today-short-drama-storyboard.git ~/.today/skills/user/short-drama-storyboard
git clone https://github.com/AlibabaDamo888/today-short-drama-novel-analyze.git ~/.today/skills/user/short-drama-novel-analyze
git clone https://github.com/AlibabaDamo888/today-short-drama-review.git ~/.today/skills/user/short-drama-review
git clone https://github.com/AlibabaDamo888/today-short-drama-develop.git ~/.today/skills/user/short-drama-develop
git clone https://github.com/AlibabaDamo888/today-effective-html.git ~/.today/skills/user/effective-html
git clone https://github.com/AlibabaDamo888/today-html-plan.git ~/.today/skills/user/html-plan
git clone https://github.com/AlibabaDamo888/today-one-pager.git ~/.today/skills/user/one-pager
git clone https://github.com/AlibabaDamo888/today-big-pics-little-words.git ~/.today/skills/user/big-pics-little-words
git clone https://github.com/AlibabaDamo888/today-design-artifact.git ~/.today/skills/user/design-artifact
git clone https://github.com/AlibabaDamo888/today-html-prototype.git ~/.today/skills/user/html-prototype
git clone https://github.com/AlibabaDamo888/today-html-wireframe.git ~/.today/skills/user/html-wireframe
git clone https://github.com/AlibabaDamo888/today-html-diagram.git ~/.today/skills/user/html-diagram
git clone https://github.com/AlibabaDamo888/today-positioning-mapper.git ~/.today/skills/user/positioning-mapper
git clone https://github.com/AlibabaDamo888/today-ad-creative-builder.git ~/.today/skills/user/ad-creative-builder
git clone https://github.com/AlibabaDamo888/today-offer-claims-registry.git ~/.today/skills/user/offer-claims-registry
git clone https://github.com/AlibabaDamo888/today-content-quality-auditor.git ~/.today/skills/user/content-quality-auditor
git clone https://github.com/AlibabaDamo888/today-brand-language-codifier.git ~/.today/skills/user/brand-language-codifier
git clone https://github.com/AlibabaDamo888/today-story-bank-builder.git ~/.today/skills/user/story-bank-builder
git clone https://github.com/AlibabaDamo888/today-message-house-builder.git ~/.today/skills/user/message-house-builder
git clone https://github.com/AlibabaDamo888/today-pricing-packaging-planner.git ~/.today/skills/user/pricing-packaging-planner
git clone https://github.com/AlibabaDamo888/today-launch-readiness-auditor.git ~/.today/skills/user/launch-readiness-auditor
git clone https://github.com/AlibabaDamo888/today-short-video-scripter.git ~/.today/skills/user/short-video-scripter
git clone https://github.com/AlibabaDamo888/today-social-calendar-builder.git ~/.today/skills/user/social-calendar-builder
git clone https://github.com/AlibabaDamo888/today-voice-dossier-builder.git ~/.today/skills/user/voice-dossier-builder
git clone https://github.com/AlibabaDamo888/today-before-you-build.git ~/.today/skills/user/before-you-build
git clone https://github.com/AlibabaDamo888/today-data-storytelling.git ~/.today/skills/user/data-storytelling
git clone https://github.com/AlibabaDamo888/today-kpi-dashboard-design.git ~/.today/skills/user/kpi-dashboard-design
git clone https://github.com/AlibabaDamo888/today-postmortem-writing.git ~/.today/skills/user/postmortem-writing
git clone https://github.com/AlibabaDamo888/today-prompt-engineering-patterns.git ~/.today/skills/user/prompt-engineering-patterns
git clone https://github.com/AlibabaDamo888/today-interaction-design.git ~/.today/skills/user/interaction-design
git clone https://github.com/AlibabaDamo888/today-responsive-design.git ~/.today/skills/user/responsive-design
git clone https://github.com/AlibabaDamo888/today-visual-design-foundations.git ~/.today/skills/user/visual-design-foundations
git clone https://github.com/AlibabaDamo888/today-nda-review.git ~/.today/skills/user/nda-review
git clone https://github.com/AlibabaDamo888/today-vendor-agreement-review.git ~/.today/skills/user/vendor-agreement-review
git clone https://github.com/AlibabaDamo888/today-saas-msa-review.git ~/.today/skills/user/saas-msa-review
git clone https://github.com/AlibabaDamo888/today-renewal-tracker.git ~/.today/skills/user/renewal-tracker
git clone https://github.com/AlibabaDamo888/today-review-proposals.git ~/.today/skills/user/review-proposals
git clone https://github.com/AlibabaDamo888/today-seo-audit.git ~/.today/skills/user/seo-audit
git clone https://github.com/AlibabaDamo888/today-seo-geo.git ~/.today/skills/user/seo-geo
git clone https://github.com/AlibabaDamo888/today-seo-cluster.git ~/.today/skills/user/seo-cluster
git clone https://github.com/AlibabaDamo888/today-seo-content-brief.git ~/.today/skills/user/seo-content-brief
git clone https://github.com/AlibabaDamo888/today-blog-orchestrator.git ~/.today/skills/user/blog-orchestrator
git clone https://github.com/AlibabaDamo888/today-blog-outline.git ~/.today/skills/user/blog-outline
git clone https://github.com/AlibabaDamo888/today-blog-factcheck.git ~/.today/skills/user/blog-factcheck
git clone https://github.com/AlibabaDamo888/today-blog-strategy.git ~/.today/skills/user/blog-strategy
git clone https://github.com/AlibabaDamo888/today-blog-style.git ~/.today/skills/user/blog-style
git clone https://github.com/AlibabaDamo888/today-backlink-audit.git ~/.today/skills/user/backlink-audit
git clone https://github.com/AlibabaDamo888/today-content-planner.git ~/.today/skills/user/content-planner
git clone https://github.com/AlibabaDamo888/today-ecommerce-seo.git ~/.today/skills/user/ecommerce-seo
git clone https://github.com/AlibabaDamo888/today-geo-optimizer.git ~/.today/skills/user/geo-optimizer
git clone https://github.com/AlibabaDamo888/today-api-designer.git ~/.today/skills/user/api-designer
git clone https://github.com/AlibabaDamo888/today-architecture-designer.git ~/.today/skills/user/architecture-designer
git clone https://github.com/AlibabaDamo888/today-security-reviewer.git ~/.today/skills/user/security-reviewer
git clone https://github.com/AlibabaDamo888/today-spec-miner.git ~/.today/skills/user/spec-miner
git clone https://github.com/AlibabaDamo888/today-test-master.git ~/.today/skills/user/test-master
git clone https://github.com/AlibabaDamo888/today-taste-copywriting.git ~/.today/skills/user/taste-copywriting
git clone https://github.com/AlibabaDamo888/today-design-taste-frontend.git ~/.today/skills/user/design-taste-frontend
git clone https://github.com/AlibabaDamo888/today-impeccable.git ~/.today/skills/user/impeccable
git clone https://github.com/AlibabaDamo888/today-antialgorithm.git ~/.today/skills/user/antialgorithm
```

```bash
# 第七批 2 个
git clone https://github.com/AlibabaDamo888/today-zhao-yang-mao.git ~/.today/skills/user/zhao-yang-mao
git clone https://github.com/AlibabaDamo888/today-resource-radar.git ~/.today/skills/user/resource-radar
```


```bash
# 第八批 3 个（来自 @Huahuazo 推文）
git clone https://github.com/AlibabaDamo888/today-svgdiagram.git ~/.today/skills/user/svgdiagram
git clone https://github.com/AlibabaDamo888/today-magic-scraper.git ~/.today/skills/user/magic-scraper
git clone https://github.com/AlibabaDamo888/today-moltskin-browser.git ~/.today/skills/user/moltskin-browser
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
├── weekly-review/
├── x-post-reader/
├── daily-60s/
├── yichen-research/
├── nature-writing/
├── nature-polishing/
├── nature-reader/
├── nature-citation/
├── nature-paper-xray/
├── nature-paper2ppt/
├── nature-proposal-writer/
├── nature-reviewer/
├── nature-response/
├── nature-figure/
├── nature-statistics/
├── nature-literature-pipeline/
├── nature-experiment-log/
├── literature-review/
├── paper-lookup/
├── scientific-writing/
├── scholar-evaluation/
├── scientific-critical-thinking/
├── scientific-brainstorming/
├── hypothesis-generation/
├── market-research-reports/
├── scientific-slides/
├── scientific-visualization/
├── markdown-mermaid-writing/
├── venue-templates/
├── research-grants/
├── latex-posters/
├── pptx-posters/
├── trader-analyst/
├── trader-news/
├── trader-risk/
├── trader-budget/
├── trader-entry/
├── trader-exit/
├── trader-alerts/
├── trader-scanner/
├── trader-timemachine/
├── trader-pelosi/
├── us-stock-analysis/
├── market-news-analyst/
├── position-sizer/
├── options-strategy-advisor/
├── crypto-regime-analyzer/
├── market-environment-analysis/
├── trade-performance-coach/
├── trader-memory-core/
├── weekly-performance-digest/
├── scenario-analyzer/
├── sector-analyst/
├── market-breadth-analyzer/
├── earnings-call-analysis/
├── portfolio-review/
├── trade-postmortem/
├── stock-valuation/
├── animation-principles/
├── motion-art-direction/
├── explainer-video/
├── chart-animation/
├── lower-thirds/
├── animated-infographic/
├── talking-head-b-roll/
├── javascript-animation/
├── stick-figure/
├── map-route/
├── graph/
├── breakdown/
├── vox/
├── minimalistic-graphics/
├── claude-drawing/
├── brand-identity/
├── founder-board/
├── founder-offer/
├── founder-pricing/
├── founder-cfo/
├── founder-marketing/
├── founder-plan/
├── founder-consumer/
├── li-audit/
├── li-profile/
├── li-comment/
├── li-reply/
├── fluent-vocab/
├── fluent-speaking/
├── fluent-reading/
├── fluent-progress/
├── fluent-review/
├── kaogong-study-tracker/
├── blue-ocean-strategy/
├── predictable-revenue/
├── one-page-marketing/
├── 37signals-way/
├── contagious/
├── hooked-ux/
├── design-sprint/
├── lean-analytics/
├── monetizing-innovation/
├── book-to-skill/
├── today-geo-global/
├── today-geo-cn/
├── code-review-and-quality/
├── code-simplification/
├── debugging-and-error-recovery/
├── planning-and-task-breakdown/
├── spec-driven-development/
├── documentation-and-adrs/
├── security-and-hardening/
├── performance-optimization/
├── animation-vocabulary/
├── apple-design/
├── choreograph/
├── improve-animations/
├── fix-layout-shift/
├── pick-ui-library/
├── ui-research/
├── learn-taste/
├── waza-check/
├── waza-health/
├── waza-hunt/
├── waza-learn/
├── waza-read/
├── waza-think/
├── waza-ui/
├── waza-write/
├── short-drama-write/
├── short-drama-storyboard/
├── short-drama-novel-analyze/
├── short-drama-review/
├── short-drama-develop/
├── effective-html/
├── html-plan/
├── one-pager/
├── big-pics-little-words/
├── design-artifact/
├── html-prototype/
├── html-wireframe/
├── html-diagram/
├── positioning-mapper/
├── ad-creative-builder/
├── offer-claims-registry/
├── content-quality-auditor/
├── brand-language-codifier/
├── story-bank-builder/
├── message-house-builder/
├── pricing-packaging-planner/
├── launch-readiness-auditor/
├── short-video-scripter/
├── social-calendar-builder/
├── voice-dossier-builder/
├── before-you-build/
├── data-storytelling/
├── kpi-dashboard-design/
├── postmortem-writing/
├── prompt-engineering-patterns/
├── interaction-design/
├── responsive-design/
├── visual-design-foundations/
├── nda-review/
├── vendor-agreement-review/
├── saas-msa-review/
├── renewal-tracker/
├── review-proposals/
├── seo-audit/
├── seo-geo/
├── seo-cluster/
├── seo-content-brief/
├── blog-orchestrator/
├── blog-outline/
├── blog-factcheck/
├── blog-strategy/
├── blog-style/
├── backlink-audit/
├── content-planner/
├── ecommerce-seo/
├── geo-optimizer/
├── api-designer/
├── architecture-designer/
├── security-reviewer/
├── spec-miner/
├── test-master/
├── taste-copywriting/
├── design-taste-frontend/
├── impeccable/
├── antialgorithm/
├── zhao-yang-mao/
├── resource-radar/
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
- **第五批 100 个（X 高流量推荐）**：43 个带本地 Python/Node 脚本（只读写本地文件、做排版/体检/抽帧/校验，不联网、不读凭据），57 个纯提示词；全部经 `skillspector --no-llm` 扫描 + 人工逐条读源码裁定。
- **第六批 84 个**：全部是纯提示词技能（写代码、做设计、写文案、法务/SEO 审阅方法），不带脚本、不联网、不读凭据。
- **第七批 2 个**：`zhao-yang-mao` 带 10 个本地 Python 脚本 + 1 个 Windows ps1（只读公开页面与本机 CDP 浏览器，不下单、不填个人信息）；`resource-radar` 带 1 个零依赖 Bot API 客户端（只连自己配的 `RADAR_URL`，无遥测）。全部经 `skillspector --no-llm` 扫描 + 人工读源码，结论写在各仓库 README。
- **第八批 3 个**：`svgdiagram` 运行时从 npm 装 `svgdiagram-ai@0.4.0`（AGPL，本地渲染、装完离线、不联网不传图）；`magic-scraper` 是上游 MIT 的本地 Python 抓取源码，只用于公开页面基础抓取（不登录、不碰验证码、不装反检测/验证码可选依赖），装好后联网只访问用户给的 URL。`moltskin-browser` 只含中文文档与上游原文，不含任何脚本或二进制（代码与内核由读者从上游官方仓库/Releases 自行获取）；文档已写明反检测、多开、代理轮换与批量操作可能违反目标站点条款并导致封号，风险由使用者自负，禁止违法用途。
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

- **第五批 · x-post-reader** — © 各上游作者 · escape9th · https://github.com/escape9th/x-post-reader · MIT
- **第五批 · daily-60s** — © 各上游作者 · vikiboss · https://github.com/vikiboss/60s · MIT
- **第五批 · yichen-research** — © 各上游作者 · mcncarl · https://github.com/mcncarl/yichen-research-skill · MIT
- **第五批 · nature-writing** — © 各上游作者 · Yuan1z0825 · https://github.com/Yuan1z0825/nature-skills · Apache-2.0
- **第五批 · nature-polishing** — © 各上游作者 · Yuan1z0825 · https://github.com/Yuan1z0825/nature-skills · Apache-2.0
- **第五批 · nature-reader** — © 各上游作者 · Yuan1z0825 · https://github.com/Yuan1z0825/nature-skills · Apache-2.0
- **第五批 · nature-citation** — © 各上游作者 · Yuan1z0825 · https://github.com/Yuan1z0825/nature-skills · Apache-2.0
- **第五批 · nature-paper-xray** — © 各上游作者 · Yuan1z0825 · https://github.com/Yuan1z0825/nature-skills · Apache-2.0
- **第五批 · nature-paper2ppt** — © 各上游作者 · Yuan1z0825 · https://github.com/Yuan1z0825/nature-skills · Apache-2.0
- **第五批 · nature-proposal-writer** — © 各上游作者 · Yuan1z0825 · https://github.com/Yuan1z0825/nature-skills · Apache-2.0
- **第五批 · nature-reviewer** — © 各上游作者 · Yuan1z0825 · https://github.com/Yuan1z0825/nature-skills · Apache-2.0
- **第五批 · nature-response** — © 各上游作者 · Yuan1z0825 · https://github.com/Yuan1z0825/nature-skills · Apache-2.0
- **第五批 · nature-figure** — © 各上游作者 · Yuan1z0825 · https://github.com/Yuan1z0825/nature-skills · Apache-2.0
- **第五批 · nature-statistics** — © 各上游作者 · Yuan1z0825 · https://github.com/Yuan1z0825/nature-skills · Apache-2.0
- **第五批 · nature-literature-pipeline** — © 各上游作者 · Yuan1z0825 · https://github.com/Yuan1z0825/nature-skills · Apache-2.0
- **第五批 · nature-experiment-log** — © 各上游作者 · Yuan1z0825 · https://github.com/Yuan1z0825/nature-skills · Apache-2.0
- **第五批 · literature-review** — © 各上游作者 · K-Dense-AI · https://github.com/K-Dense-AI/scientific-agent-skills · MIT
- **第五批 · paper-lookup** — © 各上游作者 · K-Dense-AI · https://github.com/K-Dense-AI/scientific-agent-skills · MIT
- **第五批 · scientific-writing** — © 各上游作者 · K-Dense-AI · https://github.com/K-Dense-AI/scientific-agent-skills · MIT
- **第五批 · scholar-evaluation** — © 各上游作者 · K-Dense-AI · https://github.com/K-Dense-AI/scientific-agent-skills · MIT
- **第五批 · scientific-critical-thinking** — © 各上游作者 · K-Dense-AI · https://github.com/K-Dense-AI/scientific-agent-skills · MIT
- **第五批 · scientific-brainstorming** — © 各上游作者 · K-Dense-AI · https://github.com/K-Dense-AI/scientific-agent-skills · MIT
- **第五批 · hypothesis-generation** — © 各上游作者 · K-Dense-AI · https://github.com/K-Dense-AI/scientific-agent-skills · MIT
- **第五批 · market-research-reports** — © 各上游作者 · K-Dense-AI · https://github.com/K-Dense-AI/scientific-agent-skills · MIT
- **第五批 · scientific-slides** — © 各上游作者 · K-Dense-AI · https://github.com/K-Dense-AI/scientific-agent-skills · MIT
- **第五批 · scientific-visualization** — © 各上游作者 · K-Dense-AI · https://github.com/K-Dense-AI/scientific-agent-skills · MIT
- **第五批 · markdown-mermaid-writing** — © 各上游作者 · K-Dense-AI · https://github.com/K-Dense-AI/scientific-agent-skills · MIT
- **第五批 · venue-templates** — © 各上游作者 · K-Dense-AI · https://github.com/K-Dense-AI/scientific-agent-skills · MIT
- **第五批 · research-grants** — © 各上游作者 · K-Dense-AI · https://github.com/K-Dense-AI/scientific-agent-skills · MIT
- **第五批 · latex-posters** — © 各上游作者 · K-Dense-AI · https://github.com/K-Dense-AI/scientific-agent-skills · MIT
- **第五批 · pptx-posters** — © 各上游作者 · K-Dense-AI · https://github.com/K-Dense-AI/scientific-agent-skills · MIT
- **第五批 · trader-analyst** — © 各上游作者 · Jakeschincariol · https://github.com/Jakeschincariol/day-trader-skill · MIT
- **第五批 · trader-news** — © 各上游作者 · Jakeschincariol · https://github.com/Jakeschincariol/day-trader-skill · MIT
- **第五批 · trader-risk** — © 各上游作者 · Jakeschincariol · https://github.com/Jakeschincariol/day-trader-skill · MIT
- **第五批 · trader-budget** — © 各上游作者 · Jakeschincariol · https://github.com/Jakeschincariol/day-trader-skill · MIT
- **第五批 · trader-entry** — © 各上游作者 · Jakeschincariol · https://github.com/Jakeschincariol/day-trader-skill · MIT
- **第五批 · trader-exit** — © 各上游作者 · Jakeschincariol · https://github.com/Jakeschincariol/day-trader-skill · MIT
- **第五批 · trader-alerts** — © 各上游作者 · Jakeschincariol · https://github.com/Jakeschincariol/day-trader-skill · MIT
- **第五批 · trader-scanner** — © 各上游作者 · Jakeschincariol · https://github.com/Jakeschincariol/day-trader-skill · MIT
- **第五批 · trader-timemachine** — © 各上游作者 · Jakeschincariol · https://github.com/Jakeschincariol/day-trader-skill · MIT
- **第五批 · trader-pelosi** — © 各上游作者 · Jakeschincariol · https://github.com/Jakeschincariol/day-trader-skill · MIT
- **第五批 · us-stock-analysis** — © 各上游作者 · tradermonty · https://github.com/tradermonty/claude-trading-skills · MIT
- **第五批 · market-news-analyst** — © 各上游作者 · tradermonty · https://github.com/tradermonty/claude-trading-skills · MIT
- **第五批 · position-sizer** — © 各上游作者 · tradermonty · https://github.com/tradermonty/claude-trading-skills · MIT
- **第五批 · options-strategy-advisor** — © 各上游作者 · tradermonty · https://github.com/tradermonty/claude-trading-skills · MIT
- **第五批 · crypto-regime-analyzer** — © 各上游作者 · tradermonty · https://github.com/tradermonty/claude-trading-skills · MIT
- **第五批 · market-environment-analysis** — © 各上游作者 · tradermonty · https://github.com/tradermonty/claude-trading-skills · MIT
- **第五批 · trade-performance-coach** — © 各上游作者 · tradermonty · https://github.com/tradermonty/claude-trading-skills · MIT
- **第五批 · trader-memory-core** — © 各上游作者 · tradermonty · https://github.com/tradermonty/claude-trading-skills · MIT
- **第五批 · weekly-performance-digest** — © 各上游作者 · tradermonty · https://github.com/tradermonty/claude-trading-skills · MIT
- **第五批 · scenario-analyzer** — © 各上游作者 · tradermonty · https://github.com/tradermonty/claude-trading-skills · MIT
- **第五批 · sector-analyst** — © 各上游作者 · tradermonty · https://github.com/tradermonty/claude-trading-skills · MIT
- **第五批 · market-breadth-analyzer** — © 各上游作者 · tradermonty · https://github.com/tradermonty/claude-trading-skills · MIT
- **第五批 · earnings-call-analysis** — © 各上游作者 · yennanliu · https://github.com/yennanliu/InvestSkill · MIT
- **第五批 · portfolio-review** — © 各上游作者 · yennanliu · https://github.com/yennanliu/InvestSkill · MIT
- **第五批 · trade-postmortem** — © 各上游作者 · yennanliu · https://github.com/yennanliu/InvestSkill · MIT
- **第五批 · stock-valuation** — © 各上游作者 · yennanliu · https://github.com/yennanliu/InvestSkill · MIT
- **第五批 · animation-principles** — © 各上游作者 · iart-ai · https://github.com/iart-ai/motion-skills · MIT
- **第五批 · motion-art-direction** — © 各上游作者 · iart-ai · https://github.com/iart-ai/motion-skills · MIT
- **第五批 · explainer-video** — © 各上游作者 · iart-ai · https://github.com/iart-ai/motion-skills · MIT
- **第五批 · chart-animation** — © 各上游作者 · iart-ai · https://github.com/iart-ai/motion-skills · MIT
- **第五批 · lower-thirds** — © 各上游作者 · iart-ai · https://github.com/iart-ai/motion-skills · MIT
- **第五批 · animated-infographic** — © 各上游作者 · iart-ai · https://github.com/iart-ai/motion-skills · MIT
- **第五批 · talking-head-b-roll** — © 各上游作者 · iart-ai · https://github.com/iart-ai/motion-skills · MIT
- **第五批 · javascript-animation** — © 各上游作者 · iart-ai · https://github.com/iart-ai/motion-skills · MIT
- **第五批 · stick-figure** — © 各上游作者 · artemnovitckii · https://github.com/artemnovitckii/claude-animation-skills · MIT
- **第五批 · map-route** — © 各上游作者 · artemnovitckii · https://github.com/artemnovitckii/claude-animation-skills · MIT
- **第五批 · graph** — © 各上游作者 · artemnovitckii · https://github.com/artemnovitckii/claude-animation-skills · MIT
- **第五批 · breakdown** — © 各上游作者 · artemnovitckii · https://github.com/artemnovitckii/claude-animation-skills · MIT
- **第五批 · vox** — © 各上游作者 · artemnovitckii · https://github.com/artemnovitckii/claude-animation-skills · MIT
- **第五批 · minimalistic-graphics** — © 各上游作者 · artemnovitckii · https://github.com/artemnovitckii/claude-animation-skills · MIT
- **第五批 · claude-drawing** — © 各上游作者 · cloveric · https://github.com/cloveric/claude-drawing-skill · MIT
- **第五批 · brand-identity** — © 各上游作者 · fatihaydost · https://github.com/fatihaydost/brand-identity-skill · MIT
- **第五批 · founder-board** — © 各上游作者 · Jakeschincariol · https://github.com/Jakeschincariol/founder-skill · MIT
- **第五批 · founder-offer** — © 各上游作者 · Jakeschincariol · https://github.com/Jakeschincariol/founder-skill · MIT
- **第五批 · founder-pricing** — © 各上游作者 · Jakeschincariol · https://github.com/Jakeschincariol/founder-skill · MIT
- **第五批 · founder-cfo** — © 各上游作者 · Jakeschincariol · https://github.com/Jakeschincariol/founder-skill · MIT
- **第五批 · founder-marketing** — © 各上游作者 · Jakeschincariol · https://github.com/Jakeschincariol/founder-skill · MIT
- **第五批 · founder-plan** — © 各上游作者 · Jakeschincariol · https://github.com/Jakeschincariol/founder-skill · MIT
- **第五批 · founder-consumer** — © 各上游作者 · Jakeschincariol · https://github.com/Jakeschincariol/founder-skill · MIT
- **第五批 · li-audit** — © 各上游作者 · Jakeschincariol · https://github.com/Jakeschincariol/linkedin-agent-skill · MIT
- **第五批 · li-profile** — © 各上游作者 · Jakeschincariol · https://github.com/Jakeschincariol/linkedin-agent-skill · MIT
- **第五批 · li-comment** — © 各上游作者 · Jakeschincariol · https://github.com/Jakeschincariol/linkedin-agent-skill · MIT
- **第五批 · li-reply** — © 各上游作者 · Jakeschincariol · https://github.com/Jakeschincariol/linkedin-agent-skill · MIT
- **第五批 · fluent-vocab** — © 各上游作者 · m98 · https://github.com/m98/fluent · MIT
- **第五批 · fluent-speaking** — © 各上游作者 · m98 · https://github.com/m98/fluent · MIT
- **第五批 · fluent-reading** — © 各上游作者 · m98 · https://github.com/m98/fluent · MIT
- **第五批 · fluent-progress** — © 各上游作者 · m98 · https://github.com/m98/fluent · MIT
- **第五批 · fluent-review** — © 各上游作者 · m98 · https://github.com/m98/fluent · MIT
- **第五批 · kaogong-study-tracker** — © 各上游作者 · KaguraNanaga · https://github.com/KaguraNanaga/kaogong-study-tracker · MIT
- **第五批 · blue-ocean-strategy** — © 各上游作者 · wondelai · https://github.com/wondelai/skills · MIT
- **第五批 · predictable-revenue** — © 各上游作者 · wondelai · https://github.com/wondelai/skills · MIT
- **第五批 · one-page-marketing** — © 各上游作者 · wondelai · https://github.com/wondelai/skills · MIT
- **第五批 · 37signals-way** — © 各上游作者 · wondelai · https://github.com/wondelai/skills · MIT
- **第五批 · contagious** — © 各上游作者 · wondelai · https://github.com/wondelai/skills · MIT
- **第五批 · hooked-ux** — © 各上游作者 · wondelai · https://github.com/wondelai/skills · MIT
- **第五批 · design-sprint** — © 各上游作者 · wondelai · https://github.com/wondelai/skills · MIT
- **第五批 · lean-analytics** — © 各上游作者 · wondelai · https://github.com/wondelai/skills · MIT
- **第五批 · monetizing-innovation** — © 各上游作者 · wondelai · https://github.com/wondelai/skills · MIT
- **第五批 · book-to-skill** — © 各上游作者 · virgiliojr94 · https://github.com/virgiliojr94/book-to-skill · MIT

- **第六批 · code-review-and-quality** — © 各上游作者 · addyosmani · https://github.com/addyosmani/agent-skills · MIT
- **第六批 · code-simplification** — © 各上游作者 · addyosmani · https://github.com/addyosmani/agent-skills · MIT
- **第六批 · debugging-and-error-recovery** — © 各上游作者 · addyosmani · https://github.com/addyosmani/agent-skills · MIT
- **第六批 · planning-and-task-breakdown** — © 各上游作者 · addyosmani · https://github.com/addyosmani/agent-skills · MIT
- **第六批 · spec-driven-development** — © 各上游作者 · addyosmani · https://github.com/addyosmani/agent-skills · MIT
- **第六批 · documentation-and-adrs** — © 各上游作者 · addyosmani · https://github.com/addyosmani/agent-skills · MIT
- **第六批 · security-and-hardening** — © 各上游作者 · addyosmani · https://github.com/addyosmani/agent-skills · MIT
- **第六批 · performance-optimization** — © 各上游作者 · addyosmani · https://github.com/addyosmani/agent-skills · MIT
- **第六批 · animation-vocabulary** — © 各上游作者 · emilkowalski · https://github.com/emilkowalski/skills · MIT
- **第六批 · apple-design** — © 各上游作者 · emilkowalski · https://github.com/emilkowalski/skills · MIT
- **第六批 · choreograph** — © 各上游作者 · emilkowalski · https://github.com/emilkowalski/skills · MIT
- **第六批 · improve-animations** — © 各上游作者 · emilkowalski · https://github.com/emilkowalski/skills · MIT
- **第六批 · fix-layout-shift** — © 各上游作者 · emilkowalski · https://github.com/emilkowalski/skills · MIT
- **第六批 · pick-ui-library** — © 各上游作者 · emilkowalski · https://github.com/emilkowalski/skills · MIT
- **第六批 · ui-research** — © 各上游作者 · emilkowalski · https://github.com/emilkowalski/skills · MIT
- **第六批 · learn-taste** — © 各上游作者 · emilkowalski · https://github.com/emilkowalski/skills · MIT
- **第六批 · waza-check** — © 各上游作者 · tw93 · https://github.com/tw93/Waza · MIT
- **第六批 · waza-health** — © 各上游作者 · tw93 · https://github.com/tw93/Waza · MIT
- **第六批 · waza-hunt** — © 各上游作者 · tw93 · https://github.com/tw93/Waza · MIT
- **第六批 · waza-learn** — © 各上游作者 · tw93 · https://github.com/tw93/Waza · MIT
- **第六批 · waza-read** — © 各上游作者 · tw93 · https://github.com/tw93/Waza · MIT
- **第六批 · waza-think** — © 各上游作者 · tw93 · https://github.com/tw93/Waza · MIT
- **第六批 · waza-ui** — © 各上游作者 · tw93 · https://github.com/tw93/Waza · MIT
- **第六批 · waza-write** — © 各上游作者 · tw93 · https://github.com/tw93/Waza · MIT
- **第六批 · short-drama-write** — © 各上游作者 · zenstory-ai · https://github.com/zenstory-ai/drama-skills · MIT
- **第六批 · short-drama-storyboard** — © 各上游作者 · zenstory-ai · https://github.com/zenstory-ai/drama-skills · MIT
- **第六批 · short-drama-novel-analyze** — © 各上游作者 · zenstory-ai · https://github.com/zenstory-ai/drama-skills · MIT
- **第六批 · short-drama-review** — © 各上游作者 · zenstory-ai · https://github.com/zenstory-ai/drama-skills · MIT
- **第六批 · short-drama-develop** — © 各上游作者 · zenstory-ai · https://github.com/zenstory-ai/drama-skills · MIT
- **第六批 · effective-html** — © 各上游作者 · plannotator · https://github.com/plannotator/effective-html · MIT
- **第六批 · html-plan** — © 各上游作者 · plannotator · https://github.com/plannotator/effective-html · MIT
- **第六批 · one-pager** — © 各上游作者 · plannotator · https://github.com/plannotator/effective-html · MIT
- **第六批 · big-pics-little-words** — © 各上游作者 · plannotator · https://github.com/plannotator/effective-html · MIT
- **第六批 · design-artifact** — © 各上游作者 · plannotator · https://github.com/plannotator/effective-html · MIT
- **第六批 · html-prototype** — © 各上游作者 · plannotator · https://github.com/plannotator/effective-html · MIT
- **第六批 · html-wireframe** — © 各上游作者 · plannotator · https://github.com/plannotator/effective-html · MIT
- **第六批 · html-diagram** — © 各上游作者 · plannotator · https://github.com/plannotator/effective-html · MIT
- **第六批 · positioning-mapper** — © 各上游作者 · aaron-he-zhu · https://github.com/aaron-he-zhu/aaron-marketing-skills · Apache-2.0
- **第六批 · ad-creative-builder** — © 各上游作者 · aaron-he-zhu · https://github.com/aaron-he-zhu/aaron-marketing-skills · Apache-2.0
- **第六批 · offer-claims-registry** — © 各上游作者 · aaron-he-zhu · https://github.com/aaron-he-zhu/aaron-marketing-skills · Apache-2.0
- **第六批 · content-quality-auditor** — © 各上游作者 · aaron-he-zhu · https://github.com/aaron-he-zhu/aaron-marketing-skills · Apache-2.0
- **第六批 · brand-language-codifier** — © 各上游作者 · aaron-he-zhu · https://github.com/aaron-he-zhu/aaron-marketing-skills · Apache-2.0
- **第六批 · story-bank-builder** — © 各上游作者 · aaron-he-zhu · https://github.com/aaron-he-zhu/aaron-marketing-skills · Apache-2.0
- **第六批 · message-house-builder** — © 各上游作者 · aaron-he-zhu · https://github.com/aaron-he-zhu/aaron-marketing-skills · Apache-2.0
- **第六批 · pricing-packaging-planner** — © 各上游作者 · aaron-he-zhu · https://github.com/aaron-he-zhu/aaron-marketing-skills · Apache-2.0
- **第六批 · launch-readiness-auditor** — © 各上游作者 · aaron-he-zhu · https://github.com/aaron-he-zhu/aaron-marketing-skills · Apache-2.0
- **第六批 · short-video-scripter** — © 各上游作者 · aaron-he-zhu · https://github.com/aaron-he-zhu/aaron-marketing-skills · Apache-2.0
- **第六批 · social-calendar-builder** — © 各上游作者 · aaron-he-zhu · https://github.com/aaron-he-zhu/aaron-marketing-skills · Apache-2.0
- **第六批 · voice-dossier-builder** — © 各上游作者 · aaron-he-zhu · https://github.com/aaron-he-zhu/aaron-marketing-skills · Apache-2.0
- **第六批 · before-you-build** — © 各上游作者 · wshobson · https://github.com/wshobson/agents · MIT
- **第六批 · data-storytelling** — © 各上游作者 · wshobson · https://github.com/wshobson/agents · MIT
- **第六批 · kpi-dashboard-design** — © 各上游作者 · wshobson · https://github.com/wshobson/agents · MIT
- **第六批 · postmortem-writing** — © 各上游作者 · wshobson · https://github.com/wshobson/agents · MIT
- **第六批 · prompt-engineering-patterns** — © 各上游作者 · wshobson · https://github.com/wshobson/agents · MIT
- **第六批 · interaction-design** — © 各上游作者 · wshobson · https://github.com/wshobson/agents · MIT
- **第六批 · responsive-design** — © 各上游作者 · wshobson · https://github.com/wshobson/agents · MIT
- **第六批 · visual-design-foundations** — © 各上游作者 · wshobson · https://github.com/wshobson/agents · MIT
- **第六批 · nda-review** — © 各上游作者 · anthropics · https://github.com/anthropics/claude-for-legal · Apache-2.0
- **第六批 · vendor-agreement-review** — © 各上游作者 · anthropics · https://github.com/anthropics/claude-for-legal · Apache-2.0
- **第六批 · saas-msa-review** — © 各上游作者 · anthropics · https://github.com/anthropics/claude-for-legal · Apache-2.0
- **第六批 · renewal-tracker** — © 各上游作者 · anthropics · https://github.com/anthropics/claude-for-legal · Apache-2.0
- **第六批 · review-proposals** — © 各上游作者 · anthropics · https://github.com/anthropics/claude-for-legal · Apache-2.0
- **第六批 · seo-audit** — © 各上游作者 · AgriciDaniel · https://github.com/AgriciDaniel/claude-seo · MIT
- **第六批 · seo-geo** — © 各上游作者 · AgriciDaniel · https://github.com/AgriciDaniel/claude-seo · MIT
- **第六批 · seo-cluster** — © 各上游作者 · AgriciDaniel · https://github.com/AgriciDaniel/claude-seo · MIT
- **第六批 · seo-content-brief** — © 各上游作者 · AgriciDaniel · https://github.com/AgriciDaniel/claude-seo · MIT
- **第六批 · blog-orchestrator** — © 各上游作者 · AgriciDaniel · https://github.com/AgriciDaniel/claude-blog · MIT
- **第六批 · blog-outline** — © 各上游作者 · AgriciDaniel · https://github.com/AgriciDaniel/claude-blog · MIT
- **第六批 · blog-factcheck** — © 各上游作者 · AgriciDaniel · https://github.com/AgriciDaniel/claude-blog · MIT
- **第六批 · blog-strategy** — © 各上游作者 · AgriciDaniel · https://github.com/AgriciDaniel/claude-blog · MIT
- **第六批 · blog-style** — © 各上游作者 · AgriciDaniel · https://github.com/AgriciDaniel/claude-blog · MIT
- **第六批 · backlink-audit** — © 各上游作者 · nowork-studio · https://github.com/nowork-studio/notfair-plugin · MIT
- **第六批 · content-planner** — © 各上游作者 · nowork-studio · https://github.com/nowork-studio/notfair-plugin · MIT
- **第六批 · ecommerce-seo** — © 各上游作者 · nowork-studio · https://github.com/nowork-studio/notfair-plugin · MIT
- **第六批 · geo-optimizer** — © 各上游作者 · nowork-studio · https://github.com/nowork-studio/notfair-plugin · MIT
- **第六批 · api-designer** — © 各上游作者 · Jeffallan · https://github.com/Jeffallan/claude-skills · MIT
- **第六批 · architecture-designer** — © 各上游作者 · Jeffallan · https://github.com/Jeffallan/claude-skills · MIT
- **第六批 · security-reviewer** — © 各上游作者 · Jeffallan · https://github.com/Jeffallan/claude-skills · MIT
- **第六批 · spec-miner** — © 各上游作者 · Jeffallan · https://github.com/Jeffallan/claude-skills · MIT
- **第六批 · test-master** — © 各上游作者 · Jeffallan · https://github.com/Jeffallan/claude-skills · MIT
- **第六批 · taste-copywriting** — © 各上游作者 · Leonxlnx · https://github.com/Leonxlnx/taste-skill · MIT
- **第六批 · design-taste-frontend** — © 各上游作者 · Leonxlnx · https://github.com/Leonxlnx/taste-skill · MIT
- **第六批 · impeccable** — © 各上游作者 · pbakaus · https://github.com/pbakaus/impeccable · Apache-2.0
- **第六批 · antialgorithm** — © 各上游作者 · mankidev · https://github.com/mankidev/antialgorithm · MIT

- **第七批 · zhao-yang-mao** — © 2026 找羊毛 contributors · gyf2026 · https://github.com/gyf2026/zhao-yang-mao · MIT
- **第七批 · resource-radar** — © 2026 ZiChuanLan · https://github.com/ZiChuanLan/Resource-radar · MIT
- **第八批 · svgdiagram** — © 2026 Tony Zedginidze · https://github.com/tonyzedginidze/svgdiagram · AGPL-3.0-only（生成物不受限）
- **第八批 · magic-scraper** — © Abomination81 · https://github.com/Abomination81/magic-scraper · MIT
- **第八批 · moltskin-browser** — © 2026 Orlando Liu and Moltskin contributors · https://github.com/yushui2022/Moltskin-Browser · MIT（仅文档改造，非官方，不使用其 Logo）

各独立仓库内都有 `LICENSE` 与 `NOTICE.md`（写明改动与版权归属）。

## 许可证

本索引文档以 MIT 许可证发布（见 `LICENSE`）。各技能的代码与文本遵循各自仓库里的许可证，版权归原作者与改造者所有。
