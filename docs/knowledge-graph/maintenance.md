# 知识图谱数据与维护

本图谱借鉴 [Marble Skill Taxonomy](https://github.com/withmarbleapp/os-taxonomy) 将知识点、先修关系和掌握证据分开维护的方法。知识内容与关系根据本课程公开材料独立编写，没有导入 Marble 的知识条目或数据库。沿用本仓库内容与代码许可。

## 内容来源

- 全课概览：从 `docs/cards/` 提取标题、英文名、别名、一句话定位、学习目标、审核状态及关系。只有映射到 19 讲中某一讲的卡片进入图谱；讲座之外的扩展卡不显示，相关先修与相关关系一并裁剪。旧卡以文件名为 ID，语义卡以 `card_id` 为 ID；旧文件名保留为解析别名。
- [topics.yaml](topics.yaml)：83 个细知识点与原创自测，按实际授课主题分为 11 组（分组与思维支柱的对应见构建脚本 `GROUPS`），关联一张或多张既有卡片；资源内容继续在原位置维护。可选 `pitfalls` 列出常见错误说法（`claim`）与纠正（`correction`），页面在学生展开核对要点后才显示。
- [contrasts.yaml](contrasts.yaml)：选型对照题。题干只描述情境、不点名概念，`options` 为 2–4 个知识点，`answer` 必须在选项中，另写 `why` 与改变条件后的 `boundary`。
- [relations.yaml](relations.yaml)：细知识层的先修与相关关系，包含程度、理由、来源与审核状态。
- [card-checks.yaml](card-checks.yaml)：每张卡片的导航自测及核对要点，独立记录待审核状态，不改变原卡审核状态。
- [sessions.yaml](sessions.yaml)：实际日历日期到该讲讲过的卡片及细知识点的显式映射，只收录讲稿实际讲授的内容。细知识点不从全部关联卡片推断授课日期。标题及日期从教学日历读取；停课与小组项目课保留日期以便校验，但不映射复习内容，也不进入图谱。不使用 21 讲学习蓝图。

现有卡片声明的先修按必要先修导入，并明确显示原卡没有逐条解释理由。卡片之间的相关引用按无向关系去重。新增的细知识点不继承整章先修；跨层联系仅表示“由这些卡片解释”，不会参与路径计算。

**必要先修**表示完成当前学习目标前需要的知识；**建议先修**提供有帮助的背景或实现方式。例如堆有助于高效实现 Dijkstra，但不是运行该算法的必要条件。两类先修共同保持无环；相关关系允许形成网络。

## 构建与接口

使用仓库现有环境：

```sh
uv sync --locked --dev --group site
uv run python tools/build_knowledge_graph.py
uv run mkdocs build --strict --config-file website/mkdocs.yml
```

MkDocs 在构建前自动运行相同构建器。公开输出为站点 `assets/data/course-graph.json`，生成文件被 Git 忽略，不手工编辑。命令行也支持 `--output` 指定导出位置。脚本只读取白名单内的公开资源，不读取内部讲稿、学生记录或账户数据。

JSON 的 `schema_version: 1` 接口包含：

- `nodes`：`id`、`level`（`card/topic`）、名称、英文、别名、思维支柱、学习目标、`self_check`、来源、资源及审核状态。
- `edges`：同层 `source/target`、`type`（`prerequisite/related`）、理由、来源、状态；先修另有 `strength`（`hard/soft`）。箭头从先修指向学习目标。
- `resource_links`：细知识点到卡片的 `explained_by` 关系，不参与先修路径。
- `sessions`：19 讲实际授课，`session:YYYY-MM-DD` 为标识，`lecture` 为 1–19 的讲次编号。
- `groups`：细知识点分组的 `id`、名称与思维支柱；`contrasts`：选型对照题。
- `input_sha256`：输入文件摘要，便于判断产物对应哪一版源材料。不加入当前时间，保证相同输入可重复构建。

节点分享链接采用 `#node=<ID>`。页面在站点子路径下部署时自动解析资源地址，无后端或用户数据存储。

## 修改与检查

修改细知识点时同步核对目标、自测、答案、误区及资源。知识点依据实际授课讲稿整理，但自测、误区与对照题须原创，不复制讲稿或课堂复习题原文，也不标注考试范围。复习单按组内先修顺序排列，留白页只给题目与空行，参考页另附要点与误区。关系理由应解释具体教学需要，不能仅因两个节点在相邻课次出现就新增先修。每个新增知识点需有公开来源卡，并保持原始内容不变。

```sh
uv run pytest tests/test_knowledge_graph.py
node --test tests/knowledge_graph.test.mjs
```

结构校验覆盖重复 ID、别名冲突、悬空引用、循环先修、来源白名单、路径、日期一致性及粒度混用。内容测试核对代表性学习路径；页面还需检查桌面与手机操作。AI 编写、机器校验与教师审核是不同状态，不以测试通过代替人工批准。

[返回知识地图](index.md)
