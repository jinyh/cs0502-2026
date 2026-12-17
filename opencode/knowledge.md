# 知识库索引（Knowledge Index）

> 智能体检索入口。本页机器可解析 + 人类可读。先定位实际讲次或概念，再选择最少必要卡片；不得把讲次编号和卡片编号、讲稿编号视为一一对应。

> 讲次快速路径：学生说“第 N 讲”或日期时，只检索 [`lecture-runtime-index.jsonl`](lecture-runtime-index.jsonl) 的对应单行（`"id":"第N讲"` 或 `"date":"MM-DD"`），一次得到该讲卡片、知识点与 example、Lab、visualization、figure；概念学习才按需进入下列完整索引。
>
> Lab 默认是形成性学习资源，不自动等于作业。公开作业关联见 [`../code/labs/catalog.json`](../code/labs/catalog.json)，最终以教师正式作业说明为准。

## 19 讲授课速查

2026 秋季实际授课共 19 讲（[教学日历](../docs/course/schedule.md)去掉 11-16 停课与 12-24、12-28 两次小组项目课）。每讲讲过的卡片、细知识点（`topic:` 编号，见 [`docs/knowledge-graph/topics.yaml`](../docs/knowledge-graph/topics.yaml)）与可运行资源都在 [`lecture-runtime-index.jsonl`](lecture-runtime-index.jsonl) 的一行里，由 [`docs/knowledge-graph/sessions.yaml`](../docs/knowledge-graph/sessions.yaml) 生成。`cards` 按建议学习顺序排列；一讲组合多卡，一卡可以服务多讲。

| 讲次 | 日期 | 主题 | 该讲卡片 |
|---|---|---|---|
| 第 1 讲 | 09-14 | 课程简介与计算机导论 | `01-welcome`、`02-intro-to-cs` |
| 第 2 讲 | 09-17 | 程序设计语言 | `03-programming-language` |
| 第 3 讲 | 09-21 | 数据结构一 | `04-data-structure-basics` |
| 第 4 讲 | 09-28 | 数据结构二 | `05-data-structure-advanced`、`stack-queue`、`trees-heaps`、`ext-complexity`、`ext-recursion-divide-conquer`、`algorithm-strategies` |
| 第 5 讲 | 10-12 | 计算机算法一 | `06-graph-exploration` |
| 第 6 讲 | 10-15 | 计算机算法二 | `07-greedy-algorithm`、`algorithm-strategies` |
| 第 7 讲 | 10-19 | 图灵机 | `08-turing-machine`、`computability-limits` |
| 第 8 讲 | 10-26 | 计算机体系结构 | `computer-architecture`、`09-computer-system-arch`、`data-representation`、`ext-logic-boolean` |
| 第 9 讲 | 10-29 | 操作系统 | `operating-systems`、`09-computer-system-arch` |
| 第 10 讲 | 11-02 | 软件工程 | `10-software-engineering` |
| 第 11 讲 | 11-09 | 密码与安全 | `12-information-security` |
| 第 12 讲 | 11-12 | 计算机网络 | `11-computer-network`、`ext-web-technologies` |
| 第 13 讲 | 11-23 | 数据库与数据可视化 | `13-database`、`15-data-visualization` |
| 第 14 讲 | 11-26 | 数据挖掘一 | `14-data-mining` |
| 第 15 讲 | 11-30 | 数据挖掘二 | `14-data-mining`、`17-machine-learning`、`19-recommend-system` |
| 第 16 讲 | 12-07 | 人工智能概览与机器学习一 | `16-artificial-intelligence`、`17-machine-learning`、`ml-evaluation`、`responsible-ai-systems` |
| 第 17 讲 | 12-10 | 机器学习二 | `neural-networks-transformers`、`21-llm`、`20-speech-recognition` |
| 第 18 讲 | 12-14 | 计算机视觉 | `18-computer-vision`、`neural-networks-transformers` |
| 第 19 讲 | 12-21 | 人工智能前沿 | `ai-search-planning-agents`、`rag-tool-agents`、`multimodal-models` |

讲次只用“第 N 讲”或日期。`L01`–`L21` 是早期 21 讲学习蓝图的编号，卡片 `lecture_refs` 字段和 `docs/curriculum/` 仍沿用它，与实际讲次不对应，定位讲次时不要使用；`SlideNN` 是 2025 版讲稿编号，也不等于 2026 的第 N 讲。不在 19 讲中的卡片标为“未授课（选学）”，学生没有主动问起时不推荐，也不作为复习内容。

## 讲稿来源锚点/概览卡速查

格式：`编号 | 标题 | 2025 版讲稿 | 2026 讲次 | 思维支柱 | 一句话定位 | 关键 tag`。编号与讲稿号都是来源锚点，不是讲次。

| # | 卡片 | 2025 版讲稿 | 2026 讲次 | 支柱 | 定位 | tags |
|---|---|---|---|---|---|---|
| 01 | [welcome](../docs/cards/01-welcome.md) | Slide01 | 第 1 讲 | meta | 课程地图与学习闭环 | 课程导引/学习方法 |
| 02 | [intro-to-cs](../docs/cards/02-intro-to-cs.md) | Slide02 | 第 1 讲 | 计算 | CS 边界与四大思维 | 计算思维 |
| 03 | [programming-language](../docs/cards/03-programming-language.md) | Slide03 | 第 2 讲 | 计算 | 形式语言下指令 | 编译/解释/范式 |
| 04 | [data-structure-basics](../docs/cards/04-data-structure-basics.md) | Slide04 | 第 3 讲 | 计算 | 线性表、顺序表与链表 | 逻辑结构/存储结构/链表 |
| 05 | [data-structure-advanced](../docs/cards/05-data-structure-advanced.md) | Slide05 | 第 4 讲 | 计算 | 栈/队列/递归/树/堆/复杂度 | 栈/递归/堆/Big-O |
| 06 | [graph-exploration](../docs/cards/06-graph-exploration.md) | Slide06 | 第 5 讲 | 计算 | 图遍历 BFS/DFS | 图/BFS/DFS/连通 |
| 07 | [greedy-algorithm](../docs/cards/07-greedy-algorithm.md) | Slide07 | 第 6 讲 | 计算 | 局部最优策略 | 贪心/最优子结构 |
| 08 | [turing-machine](../docs/cards/08-turing-machine.md) | Slide08 | 第 7 讲 | 计算 | 状态、纸带与转移规则 | 图灵机/转移/配置 |
| 09 | [computer-system-arch](../docs/cards/09-computer-system-arch.md) | Slide09 | 第 8 讲、第 9 讲 | 系统 | 计算机组成与操作系统 | CPU/进程/调度/同步/死锁 |
| 10 | [software-engineering](../docs/cards/10-software-engineering.md) | Slide10 | 第 10 讲 | 系统 | 复杂性系统化管理 | 生命周期/测试/内聚耦合 |
| 11 | [computer-network](../docs/cards/11-computer-network.md) | Slide11 | 第 12 讲 | 系统 | 分层协议互联 | TCP/IP/HTTP/DNS |
| 12 | [information-security](../docs/cards/12-information-security.md) | Slide12 | 第 11 讲 | 系统 | 密码学与 CIA | 对称/公钥/哈希/签名 |
| 13 | [database](../docs/cards/13-database.md) | Slide13 | 第 13 讲 | 数据 | 关系模型、代数与 DBMS | 键/关系代数/SQL/查询优化 |
| 14 | [data-mining](../docs/cards/14-data-mining.md) | Slide14 | 第 14 讲、第 15 讲 | 数据 | 从数据发现模式 | 聚类/关联规则/分类 |
| 15 | [data-visualization](../docs/cards/15-data-visualization.md) | Slide15 | 第 13 讲 | 数据 | 视觉编码与感知 | 图表/感知/EDA |
| 16 | [artificial-intelligence](../docs/cards/16-artificial-intelligence.md) | Slide16 | 第 16 讲 | 智能 | AI 范式与边界 | 图灵测试/符号/连接/Agent |
| 17 | [machine-learning](../docs/cards/17-machine-learning.md) | Slide17 | 第 15 讲、第 16 讲 | 智能 | 学习、泛化与神经网络 | 感知器/MLP/CNN/RNN/Transformer |
| 18 | [computer-vision](../docs/cards/18-computer-vision.md) | Slide18 | 第 18 讲 | 智能 | 看懂图像 | CNN/分类/检测/分割 |
| 19 | [recommend-system](../docs/cards/19-recommend-system.md) | Slide19 | 第 15 讲 | 智能 | 个性化匹配 | 协同过滤/冷启动 |
| 20 | [speech-recognition](../docs/cards/20-speech-recognition.md) | Slide20 | 第 17 讲 | 智能 | 端到端 ASR 与序列建模 | RNN/隐藏状态/WER |
| 21 | [llm](../docs/cards/21-llm.md) | Slide21 | 第 17 讲 | 智能 | 从 N-gram 到大语言模型 | 嵌入/位置/注意力/生成/幻觉 |

## 新语义概念卡（跨讲次复用）

| card id | 卡片 | 2026 讲次 | 定位 |
|---|---|---|---|
| data-representation | [数据表示与编码](../docs/cards/data-representation.md) | 第 8 讲 | 位模式、编码、采样与量化误差 |
| stack-queue | [栈、队列与状态边界](../docs/cards/stack-queue.md) | 第 4 讲 | LIFO/FIFO、边界与调度 |
| trees-heaps | [树、堆与层次结构](../docs/cards/trees-heaps.md) | 第 4 讲 | 遍历、堆序与优先队列 |
| algorithm-strategies | [算法策略](../docs/cards/algorithm-strategies.md) | 第 4 讲、第 6 讲 | 分治、贪心、动态规划、正确性 |
| computability-limits | [计算与自动化边界](../docs/cards/computability-limits.md) | 第 7 讲 | 可判定、复杂性与验证 |
| computer-architecture | [体系结构与加速器](../docs/cards/computer-architecture.md) | 第 8 讲 | ISA、局部性、CPU/GPU/NPU |
| operating-systems | [操作系统与并发](../docs/cards/operating-systems.md) | 第 9 讲 | 进程、调度、竞态、隔离 |
| distributed-systems | [分布式系统](../docs/cards/distributed-systems.md) | 未授课（选学） | 超时、重试、幂等、部分失败 |
| reproducible-computing | [可重复计算](../docs/cards/reproducible-computing.md) | 未授课（选学） | 版本、环境、证据链 |
| ai-security | [AI 应用安全](../docs/cards/ai-security.md) | 未授课（选学） | 注入、工具权限与输出验证 |
| data-lifecycle-governance | [数据生命周期与治理](../docs/cards/data-lifecycle-governance.md) | 未授课（选学） | 来源、质量、许可与责任 |
| probability-uncertainty | [概率与不确定性](../docs/cards/probability-uncertainty.md) | 未授课（选学） | 基率、抽样、证据边界 |
| hci-accessibility | [HCI 与无障碍](../docs/cards/hci-accessibility.md) | 未授课（选学） | 可用性、无障碍、校准信任 |
| ai-search-planning-agents | [AI 搜索与智能体](../docs/cards/ai-search-planning-agents.md) | 第 19 讲 | 状态空间、知识、规划、Agent |
| ml-evaluation | [ML 泛化与评价](../docs/cards/ml-evaluation.md) | 第 16 讲 | 泄漏、指标、偏差、漂移 |
| neural-networks-transformers | [神经网络与 Transformer](../docs/cards/neural-networks-transformers.md) | 第 17 讲、第 18 讲 | CNN/RNN/注意力结构偏置 |
| multimodal-models | [多模态感知](../docs/cards/multimodal-models.md) | 第 19 讲 | 图像、语音、文本对齐与融合 |
| rag-tool-agents | [RAG 与工具 Agent](../docs/cards/rag-tool-agents.md) | 第 19 讲 | 检索、引用、工具与评价 |
| responsible-ai-systems | [负责任 AI 系统](../docs/cards/responsible-ai-systems.md) | 第 16 讲 | 四大思维综合评审 |

## 兼容扩展语义卡

| 文件 | 主题 | 参考 | 2026 讲次 |
|---|---|---|---|
| [ext-complexity](../docs/cards/ext-complexity.md) | 算法复杂度 Big-O / P 与 NP | MIT 6.0001、CS50 | 第 4 讲 |
| [ext-recursion-divide-conquer](../docs/cards/ext-recursion-divide-conquer.md) | 递归与分治、归并排序 | CS61A、CS106A | 第 4 讲 |
| [ext-search-hashing](../docs/cards/ext-search-hashing.md) | 搜索、哈希与冲突 | CS50、旧版卡片 05 | 未授课（选学） |
| [ext-scientific-computing](../docs/cards/ext-scientific-computing.md) | 浮点误差、数值稳定与可重复实验 | 工程计算公共基础 | 未授课（选学） |
| [ext-web-technologies](../docs/cards/ext-web-technologies.md) | HTTP/HTML/前后端/REST、LLM API | CS50 Web | 第 12 讲 |
| [ext-logic-boolean](../docs/cards/ext-logic-boolean.md) | 布尔代数、逻辑门 | Dale Ch4 | 第 8 讲 |

## 深度专题

| 文件 | 主题 | 对应卡片 |
|---|---|---|
| [llm-deep-dive](../docs/deep/llm-deep-dive.md) | LLM 架构/训练/对齐/Agent/前沿 | 21/16/17 |
| [reinforcement-learning](../docs/deep/reinforcement-learning.md) | MDP/Q-learning/PPO/RLHF | 16/17 |
| [quantum-computing](../docs/deep/quantum-computing.md) | 叠加/纠缠/Shor/后量子密码 | 08/12 |

## 前沿注记（静态层 + 联网增量）

| 文件 | 主题 | 对应卡片 |
|---|---|---|
| [llm-frontier](../docs/frontier/llm-frontier.md) | LLM 前沿 | 21 |
| [cv-frontier](../docs/frontier/cv-frontier.md) | 计算机视觉前沿 | 18 |

## 学习路径（按需跳转）

- 按思维支柱：[`paths/by-thinking-pillar`](../docs/paths/by-thinking-pillar.md)
- 按 AI 能力：[`paths/by-ai-capability`](../docs/paths/by-ai-capability.md)
- 按读者目标：[`paths/by-reader-goal`](../docs/paths/by-reader-goal.md)
- 按跨学科桥接：[`paths/by-discipline-bridge`](../docs/paths/by-discipline-bridge.md)
- 按工程工作流：[`paths/by-engineering-workflow`](../docs/paths/by-engineering-workflow.md)

## 术语

见 [`docs/glossary.md`](../docs/glossary.md)（中英对照，按主题分组）。

## 可视化资源

见 [`code/visualizations/README.md`](../code/visualizations/README.md)：二叉堆、循环队列、汉诺塔、栈表达式；多带图灵机页面为第 7 讲选学扩展。每讲对应的页面见运行索引的 `visualizations`。

---

## 检索提示（给智能体）

- 学生按讲次学习或复习 → 先在运行索引取该讲一行，按 `cards` 顺序选 1–3 张必要卡片；需要可检查的小知识点时，按 `topics` 编号在 `docs/knowledge-graph/topics.yaml` 读取对应条目的要点、自测与误区。学生写 `LNN` 时按实际第 N 讲理解，并在回复第一句说明“按第 N 讲（日期 主题）理解”；N 大于 19 时请学生改用日期或主题。
- 学生要代码或演示 → 从该讲一行依次选择最小 example、interactive visualization、figure 或卡片主动任务；该讲没有代码资源时直接用卡片主动任务，不借用其他讲的资源。先预测再验证。
- 学生问某概念 → 先匹配 tags，只读当前卡片与必要前置；加载 `guided-learning`，先让学生预测或追踪。
- 卡片内容不足 → 可以给简短的模型生成解释或新例子，但必须标记“模型补充，非课程组审校卡片”，不得声称模型会自动补全或持久更新知识库。
- 学生要练习/模拟 → 读 `docs/assessment/blueprint.yaml`；未批准时只能称“通用课程练习”。
- 学生问“最新/进展” → 加载 `frontier-literacy`，先检查静态页 `review_status`，经同意联网，草稿只写 `student-work/`。
- 学生要深入 → 引导到 `deep/` 对应专题，而非自创内容。
- 学生问跨学科 → 读卡片“工程桥接”+ `paths/by-discipline-bridge`。
- 学生要持续复习 → 先征得同意，再用 `code/progress.py` 维护匿名本地记录；拒绝记录时仍可进行当前会话学习。
