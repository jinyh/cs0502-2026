<div class="course-hero">
  <p class="course-eyebrow">Shanghai Jiao Tong University · Fall 2026</p>
  <h1>计算机科学导论</h1>
  <p class="course-subtitle">CS0502 · Introduction to Computer Science</p>
  <p class="course-lead">面向非计算机专业理工与医学学生，从计算、系统、数据和智能四条主线建立完整的计算机科学直觉。</p>
  <div class="course-actions">
    <a class="course-button course-button-primary" href="https://jinyh.github.io/cs0502-2026/docs/course/overview/">进入课程说明</a>
    <a class="course-button" href="https://jinyh.github.io/cs0502-2026/docs/course/schedule/">查看教学日历</a>
    <a class="course-button" href="https://jinyh.github.io/cs0502-2026/code/visualizations/">交互可视化（可选）</a>
  </div>
</div>

<div class="course-facts">
  <div><span>上课时间</span><strong>周一 10:00–11:40</strong><small>单周周四 16:00–17:40</small></div>
  <div><span>上课地点</span><strong>东中院 2-203</strong><small>2026 秋季学期</small></div>
  <div><span>正式作业</span><strong>全学期 3 次</strong><small>具体安排以 Canvas 为准</small></div>
  <div><span>期末考试</span><strong>纸质材料开卷</strong><small>禁止电子资料与联网</small></div>
</div>

本课程由上海交通大学计算机学院课程组承担，面向具备微积分和线性代数基础、无计算机科学先修知识的大学二年级理工科及医学科学生。课程网站先提供正式课程说明；知识库、代码实验和课程 AI 学习助教归入可选拓展学习。课件、作业要求、提交入口与临时通知以 Canvas 为准。

<div class="module-grid">
  <section class="module-card module-card-primary">
    <span class="module-badge">课程必读</span>
    <h2>课程说明</h2>
    <p>查看本学期的正式课程信息、完整教学日历、考核方式和课堂规则。</p>
    <ul>
      <li>课程时间、地点与授课成员</li>
      <li>21 次课的主题、事件与项目节点</li>
      <li>作业、项目、课堂参与和期末规则</li>
    </ul>
    <a class="module-link" href="https://jinyh.github.io/cs0502-2026/docs/course/overview/">进入课程说明 →</a>
  </section>
  <section class="module-card module-card-optional">
    <span class="module-badge module-badge-optional">可选</span>
    <h2>拓展学习</h2>
    <p>按需要使用知识库、代码实验和课程 AI 学习助教，加深理解或进行课后练习。</p>
    <ul>
      <li>阅读补充：概念卡片、专题与前沿注记</li>
      <li>动手验证：示例、Lab 与交互可视化</li>
      <li>AI 助学：预测、提示、练习与复盘</li>
    </ul>
    <a class="module-link" href="https://jinyh.github.io/cs0502-2026/docs/extension/">查看可选拓展 →</a>
  </section>
</div>

<section class="module-card module-card-primary">
  <span class="module-badge">第 1—2 讲 · 课堂互动</span>
  <h2>无人船巡检交互实验室</h2>
  <p>船回来了，这份巡检报告能交吗？从选路线、断网实验到统计与图像复核，先预测，再改变条件、观察结果并解释原因。</p>
  <a class="module-link" href="code/visualizations/usv-inspection/index.html">进入无人船巡检实验室 →</a>
</section>

<section class="module-card module-card-primary">
  <span class="module-badge">Slide05 · 图探索</span>
  <h2>DFS 与 BFS：栈和队列怎样驱动搜索</h2>
  <p>在同一张图上逐步观察递归调用栈、先进先出队列与首次发现顺序。先预测下一步，再验证压栈、返回、入队和出队。</p>
  <a class="module-link" href="code/visualizations/graph_search.html">打开 DFS / BFS 交互演示 →</a>
</section>

<section class="module-card module-card-primary">
  <span class="module-badge">Slide06 · 贪心算法与最短路径</span>
  <h2>贪心算法：这一步选什么？</h2>
  <p>比较找零反例与活动选择规则，再逐步观察 Dijkstra 的候选、暂定距离和前驱。先预测局部选择，再检验结果。</p>
  <a class="module-link" href="code/visualizations/greedy.html">打开贪心算法交互演示 →</a>
</section>

<section class="module-card module-card-primary">
  <span class="module-badge">Slide07 · 图灵机</span>
  <h2>单带图灵机：读写一步，计算一步</h2>
  <p>同步追踪纸带、读写头、当前状态与转移规则。先预测，再单步验证逐位翻转和一元加法；可修改输入，观察零输入边界。</p>
  <a class="module-link" href="code/visualizations/turing_machine.html#flip">打开逐位翻转 →</a>
  <a class="module-link" href="code/visualizations/turing_machine.html#addition">打开一元加法 →</a>
</section>

<section class="module-card module-card-primary">
  <span class="module-badge">Slide11 · 密码与安全</span>
  <h2>Enigma原理：会变化的字母替换</h2>
  <p>用四字母教学模型追踪接线板、转子和反射器，比较动态与冻结转子，并从相同初始设置验证密文还原。</p>
  <a class="module-link" href="code/visualizations/enigma.html">打开 Enigma 交互演示 →</a>
</section>

<section class="module-card module-card-primary">
  <span class="module-badge">Slide11 · 公钥密码</span>
  <h2>RSA：公开的钥匙，秘密的还原</h2>
  <p>逐步生成密钥，观察 Alice 使用 Bob 公钥加密、公开信道传输密文、Bob 使用私钥还原；修改明文并尝试破解小整数例子。</p>
  <a class="module-link" href="code/visualizations/rsa.html">打开 RSA 交互演示 →</a>
</section>

<section class="module-card module-card-primary">
  <span class="module-badge">Slide12 · 计算机网络</span>
  <h2>路由器转发：分组头与转发表</h2>
  <p>读取分组头中的目的地址，匹配当前路由器的转发表，再选择输出接口和下一跳。比较不同目的地的路径，观察沿途设备怎样逐跳送达。</p>
  <a class="module-link" href="code/visualizations/packet_routing.html">打开分组转发交互演示 →</a>
</section>

<section class="module-card module-card-primary">
  <span class="module-badge">Slide13 · 数据库与数据可视化</span>
  <h2>SQL 选课查询</h2>
  <p>用虚构的选课记录练习按课程或日期汇总人数。学生可以改写 WHERE 条件，逐步核对筛选表和汇总表。</p>
  <a class="module-link" href="code/visualizations/query-chart.html">打开 SQL 选课查询演示</a>
</section>

<section class="module-card module-card-primary">
  <span class="module-badge">Slide14 · 数据挖掘一</span>
  <h2>聚类算法：K-Means、层次聚类与 DBSCAN</h2>
  <p>在同一批无标签点云上横向比较划分、层次与密度三种聚类方法，体验双弯月、同心圆、离群点与密度不均分布下的结果差异，并逐步追踪课件 P28、P30、P32 手算案例。</p>
  <a class="module-link" href="code/visualizations/clustering.html#compare">打开同分布对比 →</a>
  <a class="module-link" href="code/visualizations/clustering.html#dbscan">打开 DBSCAN 分步 →</a>
</section>

## 课程考核

<div class="grading-grid">
  <div><strong>30%</strong><span>3 次作业</span></div>
  <div><strong>20%</strong><span>小组项目</span></div>
  <div><strong>40%</strong><span>期末考试</span></div>
  <div><strong>10%</strong><span>课堂参与</span></div>
</div>

正式期末为纸质材料开卷，现场禁止电子资料、联网、OpenCode 和其他 LLM。作业与项目的具体要求和截止时间以 Canvas 发布的正式说明为准。

## 关于公开资源

拓展学习模块是课程讲稿的可检索、可运行补充，默认不构成必做要求，也不替代课堂教学。某个 Lab 只有被教师在 Canvas 的正式作业说明中明确指定后，才成为计分任务的一部分。

日常概念学习、复习和实验引导从 [Pi 课程助教](docs/pi-student-guide.md) 开始。需要匿名学习进度、保存复习笔记或联网查证前沿资料时，可选 [OpenCode 补充入口](docs/student-guide.md)。两端共用课程知识库、Skill 和学习命令。

文档内容使用 CC BY-SA 4.0，代码与智能体配置使用 MIT，详见 [`LICENSE`](LICENSE)。课程讲稿 PDF 版权归课程组所有，不随仓库发布。

## 致谢

“计算机科学导论”课程组
