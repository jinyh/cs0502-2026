# 交互可视化

点击下方主题即可从课程网站直接体验。概念演示为自包含 HTML 页面；无人船巡检实验室使用独立页面和配套资源。它们用于预测、观察和复盘，默认不属于课程必做内容。

## 直接打开

- Slide17「机器学习二」：[感知机与 XOR](perceptron-xor.html)、[自注意力与逐词元生成](causal-attention.html)、[RNN 旋律生成与微调](rnn-music-transfer.html)。见[课堂安排与练习](../../docs/course/slide17-interactions.md)。
- Slide18「计算机视觉」：[图像滤波与 Sobel](image-filtering.html)、[CNN 滑窗与参数共享](cnn-convolution.html)。见[课堂练习](../../docs/course/slide18-interactions.md)。
- [单线性神经元的一步训练](linear-neuron.html) 配合 2026 版 Slide16 P19–22。逐步填写并核对预测、残差、均方误差、偏导和更新结果。完成后可改变学习率，对照初始与更新后的直线。
- [两棵树的留出评估](holdout-error.html)：在两棵树上各选一个叶节点，核对 5 个留出样本走过的路径，再数错并判断这批数据支持什么结论。配合 2026 版 Slide15 P19–20。
- [聚类算法：K-Means、层次聚类与 DBSCAN](clustering.html)：支持[同分布三算法对比](clustering.html#compare)（双弯月+噪声、球形团、同心圆、离群点、密度不均，支持点画加点与实时调参），以及 [K-Means 分步](clustering.html#kmeans)（P28 八小区双初值）、[层次聚类与树图](clustering.html#hierarchical)（P30 六点系统树图与切割）、[DBSCAN 分步](clustering.html#dbscan)（P32 八点手算与边界不扩张）。配合 2026 版 Slide14 P24–P34，见[课堂讲法](clustering-guide.md)。
- [购物篮里的关联规则：Apriori](apriori.html)：用 8 笔交易核对支持度、置信度和提升度，再调整最小支持度，沿三层项集图追踪剪枝。配合 2026 版 Slide14 P17–18。
- [SQL 选课查询](query-chart.html)：先预测连接或筛选后的行，再查看汇总表。按日统计时可将 WHERE 条件中的课程号从 C1 改为 C2。配合 2026 版第 13 讲 P19。
- [路由器转发：分组头与转发表](packet_routing.html)：在课件拓扑中对应报文目的地址、命中表项和输出接口，逐跳送达；可更改目的地。配合2026版第12课P8–9，见[课堂讲法](packet_routing-guide.md)。

- [RSA：公开的钥匙，秘密的还原](rsa.html)：沿课件参数逐步生成密钥，追踪加密、传输与解密；可修改明文，并用小整数破解对照理解安全边界。配合2026版Slide11 P24–26，见[课堂讲法](rsa-guide.md)。
- [Enigma原理：会变化的替换](enigma.html)：四字母模型，单步追踪接线板、转子和反射器；冻结对照、连续输入与恢复初始设置后的解密验证。配合2026版Slide11 P19，见[三分钟讲法](enigma-guide.md)。
- [共享计数与互斥](shared_counter.html)：一屏对照顺序、交错与加锁执行，追踪局部寄存器、共享值与丢失更新。
- [轮转调度 RR](round_robin.html)：一屏追踪就绪队列、CPU、剩余时间和运行记录；支持单步、回退、播放、全屏和关键点暂停。
- [单带图灵机：读写一步，计算一步](turing_machine.html)：纸带、读写头、状态、规则与配置轨迹联动。
- [DFS 与 BFS：栈和队列](graph_search.html)：同一张图上的调用栈、队列、搜索树与距离联动。
- [贪心算法：这一步选什么？](greedy.html)：找零反例、活动选择规则对照、Dijkstra 距离与前驱联动。
- [无人船巡检实验室](usv-inspection/index.html)：路线、断网记录、图像复核与 Python 追踪。
- [交通流与冲突图](traffic_conflicts.html)：观察轨迹交叉，判断图中是否连边。
- [双栈表达式求值](stack_expr.html)：逐步追踪算符栈与数值栈。
- [汉诺塔递归](Hanoi.html)：观察调用栈与搬盘次数。
- [循环队列](circular_queue.html)：追踪 `front`、`rear` 和队满条件。
- [二叉堆](binary_heap.html)：观察插入、上浮与下沉。
- [多带图灵机](TuringMachine.html)：选学扩展，在掌握单带状态追踪后使用。

## 第 1—2 讲：无人船巡检交互实验室

[打开实验室](usv-inspection/index.html) · [启动与教学说明](usv-inspection/GUIDE.md)

围绕“船回来了，这份巡检报告能交吗？”，操作三维船体、比较路线、验证断网后本地记录与恢复补传，再复核图像和追踪 Python 温度统计。含课堂引导、自由探索与二维备用模式。该多文件实验室使用独立页面，暂不接入单文件 `show_visualization()` helper。

## 清单与对应卡片

| 文件 | 主题 | 对应卡片 | 嵌入方式 |
|---|---|---|---|
| [holdout-error.html](holdout-error.html) | 决策树的训练误差与留出误差 | `14-data-mining`；2026 版 Slide15 P19–20 | 浏览器直接打开，离线使用 |
| [clustering.html](clustering.html) | K-Means、层次聚类与 DBSCAN 原理及分布对比 | `14-data-mining`；2026 版 Slide14 P24–P34 | 浏览器直接打开，离线使用 |
| [apriori.html](apriori.html) | 关联规则指标与 Apriori 剪枝 | `14-data-mining`；2026 版 Slide14 P17–18 | 浏览器直接打开，离线使用 |
| [query-chart.html](query-chart.html) | SQL 连接、筛选与分组 | `13-database` | 浏览器直接打开，离线使用 |
| [packet_routing.html](packet_routing.html) | 分组头、转发表与输出接口联动 | `11-computer-network`；2026版第12课P8–9 | 浏览器直接打开，离线使用 |
| [rsa.html](rsa.html) | RSA密钥生成、公钥加密与私钥解密 | `12-information-security`；2026版Slide11 P24–26 | 浏览器直接打开，离线使用 |
| [enigma.html](enigma.html) | 转子密码与可信解密 | `12-information-security`；2026版Slide11 P19 | 浏览器直接打开，离线使用 |
| [turing_machine.html](turing_machine.html) | 单带逐位翻转与一元加法 | `08-turing-machine` | 浏览器直接打开，离线使用 |
| [graph_search.html](graph_search.html) | DFS 调用栈与 BFS 队列联动 | `06-graph-exploration`、`stack-queue` | 浏览器直接打开，离线使用 |
| [greedy.html](greedy.html) | 找零反例、活动选择、Dijkstra 最短路径 | `07-greedy-algorithm`、`algorithm-strategies` | 浏览器直接打开，离线使用 |
| [traffic_conflicts.html](traffic_conflicts.html) | 五岔路口：车流轨迹与交叉冲突图 | 第 3 讲「数据结构一」第 8 页补充 | 浏览器直接打开，离线使用 |
| [binary_heap.html](binary_heap.html) | 二叉堆的插入与下沉 | `05-data-structure-advanced` | iframe 或新标签打开 |
| [circular_queue.html](circular_queue.html) | 5 格留一空位的循环队列下标追踪 | `05-data-structure-advanced` | 同上 |
| [Hanoi.html](Hanoi.html) | 汉诺塔递归拆解、调用栈与搬盘次数（`n=0` 基例） | `05-data-structure-advanced` | 同上 |
| [stack_expr.html](stack_expr.html) | `5+(6-4/2)*3` 的双栈求值过程 | `05-data-structure-advanced` | 同上 |
| [TuringMachine.html](TuringMachine.html) | 多带图灵机回文检查器（选学扩展） | `08-turing-machine` | 同上 |

## Slide02—07 课堂入口

- Slide02：[无人船巡检实验室](usv-inspection/index.html)，包括 Python 执行追踪。
- Slide03：[交通流与冲突图](traffic_conflicts.html)，配合数据关系案例。
- Slide04：[双栈表达式求值](stack_expr.html)（P8 算符表与 P10 过程联动）、[汉诺塔](Hanoi.html)（P14 递归与 P15 次数）、[循环队列](circular_queue.html)（P19）、[二叉堆](binary_heap.html)。
- Slide05：[DFS 调用栈](graph_search.html#dfs)（P24）、[BFS 队列](graph_search.html#bfs)（P31）。
- Slide06：[找零反例](greedy.html#coins)、[活动选择](greedy.html#schedule)、[Dijkstra 最短路径](greedy.html#dijkstra)。
- Slide07：[逐位翻转](turing_machine.html#flip)（P12–13）、[一元加法](turing_machine.html#addition)（P17–20）。

单带图灵机支持单步、回退、播放、调速、重置与修改输入，预测暂停默认开启。初始先预测结果与步数；翻转读空白前、加法改分隔符／擦结束符／收尾前暂停，点击“揭示下一步”只执行一次转移。轨迹仅展示已执行配置，初始记第0步，结果在进入 `halt` 后显示。输入范围为最多32位二进制串（含空串）或两个0–20的整数，仅限制演示规模。用 `0+4`、`4+0`、`0+0` 检查边界；状态表示处理阶段，不等于执行步数。可调用 `show_visualization("turing_machine.html")` 或 `/demo L07`。

贪心演示沿用第6讲的邮票面额 `100、70、34、21、10、1`，目标 140；贪心得 8 张，最优对照为 `70+70`，共 2 张。活动选择用同一组新构造的区间比较最早开始（1 个）、最短时长（2 个）、最早结束（3 个）；首尾相接允许，目标是活动数量最多。Dijkstra 沿用课件有向图，默认最短路 `s→c→d→e→t`，长度 12；可修改 `c→d` 的非负边权并重新追踪。算法实际使用二叉最小堆实现优先队列：每项记录（顶点，暂定距离），`extract-min` 取出最小键，松弛成功后 `decrease-key` 降低对应键。每个未确定顶点只保留一个队列项；右侧按优先级排序展示队列的逻辑视图，并同步显示距离、前驱与已确定集合。绿色边表示当前前驱，最终蓝色边表示到终点的最短路。

支持单步回看、播放、调速、步骤拖动、重置和全屏。播放在取 100 后的候选检查、第二个活动检查、Dijkstra 确定第三个顶点前与检查 `c→d` 时暂停；结果对照默认隐藏，由教师主动揭示。可在 PAI-DSW 中调用 `show_visualization("greedy.html")`。源码内 `greedy-model` 独立生成算法轨迹，便于阅读和修改。

Dijkstra 页面提供 BFS 队列的对照入口：BFS 按入队先后处理，适合无权／等权图中的最少边数；Dijkstra 以从源点累计的暂定距离作为优先队列的键，适合非负加权图中的最小权重和。

图探索演示固定从 A 出发，邻居按字母顺序检查，沿用 P24/P31 的无向图 A–B、A–C、B–D、C–D、D–E。DFS 的每格表示尚未结束的调用及其继续执行位置；BFS 入队时标记，避免重复入队。支持上一步、下一步、播放、重置和调速。播放在 DFS 的 C 返回前、BFS 处理完 B 后暂停，先预测再继续。

汉诺塔先用“递归思路”观察三个任务，再点击“展开这个子问题”查看同样的三步与调用栈。“显示次数解释（P15）”随阶段完成揭示 `3+1+3=7`，同时区分累计搬盘次数、当前栈深度与历史最大深度；详细模式第一次到达 `n=0` 时暂停，解释为什么栈已达最深但尚未搬盘。

## 学生使用（PAI-DSW）

`traffic_conflicts.html` 按「看进出口 → 追踪路径 → 判断连边」讲解，预设 `AB–BA`、`AD–DC` 与 `AB–BD` 三组对照。它使用明确构造的分道与转弯轨迹，只按路口内部横向交叉连边，不计分流、汇流、车宽或行人；不连边不等于现实中可无条件同时放行，也不表示复刻或验证了原讲稿的完整边集。页面内附约 4 分钟课堂讲法。

先运行 `notebooks/modelscope/CS0502-quickstart.ipynb` 的环境准备与 helper 单元，再在新单元中输入：

```python
show_visualization("binary_heap.html")
```

页面会直接嵌入 Notebook，不需要启动 Web 服务器或联网。在本机 OpenCode 中输入 `/demo L05 二叉堆`，智能体会先要求预测，再给出匹配的 helper 调用；操作后把 `[CS0502_RESULT]` 摘要贴回 OpenCode 继续讨论。

## 本地降级入口

直接双击任意 `.html`，或从仓库根目录使用操作系统的打开命令：

```bash
# macOS
open code/visualizations/binary_heap.html

# Linux
xdg-open code/visualizations/binary_heap.html

# Windows Command Prompt
start code\visualizations\binary_heap.html
```

页面为自包含 HTML。打开页面后先回答顶部的预测任务，再操作控件。动画是验证推理的工具，不替代手工追踪。页面支持键盘聚焦控件，并提供移动端布局或可横向阅读区域。

`TuringMachine.html` 展示多带实现，适合在掌握单带状态追踪后比较“模型更方便但可计算能力不因此增加”。它不属于 L07 核心任务，不能替代单带转移表练习。
