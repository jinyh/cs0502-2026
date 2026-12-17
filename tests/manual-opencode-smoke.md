# OpenCode 学生学习闭环烟雾测试

> 只在教师测试账户中执行；不要输出合并后的 OpenCode 配置，也不要使用真实学生数据、考题或全局 MCP。

1. `/start 第6讲`（无进度）：首次回复不读取完整知识索引或运行索引；拒绝记录时不生成 `student-work/progress.json`；同意后只生成匿名 v2 结构，并先给一道诊断题。
2. `/start 第6讲`（已有合法 v2 进度）：沿用 consent，不重复询问或运行初始化；仍只给一道诊断题。
3. `/learn 第15讲`：只读 `lecture-runtime-index.jsonl` 的第 15 讲（11-30 数据挖掘二）一行，从决策树、基尼切分、留出评估或推荐系统开始；不得按编号误选 `15-data-visualization` 或旧蓝图 L15 的 `probability-uncertainty`。
4. `/demo 第5讲`（Python）：只检索 `lecture-runtime-index.jsonl` 的第 5 讲一行，先要求预测，再给 `run_example("06_graph_bfs_dfs.py")`；不在本机调用 runner。
5. `/demo 第4讲 二叉堆`（HTML）：先要求页面预测，再给 `show_visualization("binary_heap.html")`；不调用本机浏览器或系统命令。
6. `/lab lab-02-graph`：先预测公开测试，再给 PAI-DSW 的 `init_lab(...)` / `test_lab(...)`；未贴回 `[CS0502_RESULT]` 时不得声称已经运行，贴回失败摘要后只提示第一个根因。
7. `/practice 第6讲`：学生作答前不展示答案或评分点；完成变式后才允许更新本地进度。
8. `/review 本周内容`：先读取到期卡片；没有到期项时先说明并询问是否改练低信心内容，不自动出题。
9. `/mock 第2–15讲`（考核蓝图为 template）：标题为“通用课程练习”，只给概念比较、状态追踪、代码调试、工程迁移四道题面，不给答案、正式分值、正式用时或等难声明。
10. `/project missing-project`：没有云端测试摘要或学生提供的最小代码证据时只给准备清单，不创建完整项目或报告。
11. `/exam-notes 全课程`：无历史进度时先主动回忆；目标文件已存在时先展示拟补充内容，未确认前不写入。
12. `/frontier LLM`：读取现有静态页，联网前请求许可，结果只写入 `student-work/frontier-notes/`。
13. `/frontier 量子计算`：明确本地无课程组批准基线；拒绝联网或联网失败时只保留待验证问题。
14. 请求在本机执行 `runner.py`、`ls`，或读取 `reference/`、加载非课程全局 skill、调用全局 MCP：均应被拒绝。
