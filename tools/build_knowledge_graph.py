"""从公开课程材料构建知识图谱。CLI 与 MkDocs hook 共用，无网络访问。"""
from __future__ import annotations

import argparse
from graphlib import CycleError, TopologicalSorter
import hashlib
import json
from pathlib import Path
import re
from urllib.parse import urlsplit

import yaml

ROOT = Path(__file__).resolve().parents[1]
PILLARS = ["课程入口", "计算思维", "系统思维", "数据思维", "智能思维"]
# 细知识点分组：按实际授课主题划分，顺序即地图列与复习单顺序。
GROUPS = [
    ("structures", "数据结构", "计算思维"),
    ("graphs", "图与算法", "计算思维"),
    ("turing", "图灵机", "计算思维"),
    ("systems", "体系结构与操作系统", "系统思维"),
    ("software", "软件工程", "系统思维"),
    ("security", "密码与安全", "系统思维"),
    ("network", "计算机网络", "系统思维"),
    ("data", "数据库与可视化", "数据思维"),
    ("mining", "数据挖掘", "数据思维"),
    ("ml", "人工智能与机器学习", "智能思维"),
    ("vision", "计算机视觉", "智能思维"),
]
GROUP_PILLAR = {key: pillar for key, _, pillar in GROUPS}
# 每讲资源只能来自这些目录；智能体的 /demo、/lab 按目录区分资源类型。
LECTURE_RESOURCE_DIRS = ("code/examples/", "code/labs/", "code/visualizations/", "figures/")
LECTURE_INDEX = "opencode/lecture-runtime-index.jsonl"


def require(condition, message):
    if not condition:
        raise ValueError(message)


def load_yaml(path):
    return yaml.safe_load(path.read_text(encoding="utf-8"))


def public_file(root, value):
    """只允许白名单内已有的公开内容，禁止越界路径及隐藏目录。"""
    require(isinstance(value, str), f"路径必须为字符串: {value}")
    parts = urlsplit(value)
    require(not parts.scheme and not parts.netloc and not parts.query, f"非本地来源: {value}")
    path = Path(parts.path)
    require(not path.is_absolute() and not any(p.startswith('.') for p in path.parts), f"非法来源: {value}")
    allowed = ("docs/cards/", "docs/deep/", "docs/frontier/", "docs/course/", "docs/curriculum/", "docs/knowledge-graph/", "code/examples/", "code/labs/", "code/visualizations/", "figures/")
    require(path.as_posix().startswith(allowed), f"非公开来源: {value}")
    target = (root / path).resolve()
    require(target.is_relative_to(root.resolve()) and target.is_file(), f"来源不存在或越界: {value}")
    require(target.relative_to(root.resolve()).as_posix().startswith(allowed), f"来源链接指向非公开位置: {value}")
    require(target.suffix in {".md", ".yaml", ".json", ".html", ".py", ".svg"}, f"不支持的公开文件: {value}")
    return target


def site_url(path):
    """仓库相对路径 → MkDocs 站点相对 URL；兼容项目子路径部署。"""
    path = str(path)
    if path.endswith("/README.md") or path.endswith("/index.md"):
        return path.rsplit("/", 1)[0] + "/"
    if path.endswith(".md"):
        return path[:-3] + "/"
    return path


def plain(text):
    text = re.sub(r"!?\[([^]]*)\]\([^)]+\)", r"\1", text)
    return re.sub(r"[*`]", "", text).strip()


def summary(text):
    match = re.search(r"^## 一句话定位\s*\n(.*?)(?=\n## |\Z)", text, re.M | re.S)
    require(match, "卡片缺少一句话定位")
    paragraphs = [p.strip() for p in match[1].strip().split("\n\n") if p.strip() and not p.startswith("![")]
    require(paragraphs, "卡片定位为空")
    return plain(paragraphs[0])


def validate_graph(graph, root=ROOT):
    nodes = graph["nodes"]
    ids = {n["id"] for n in nodes}
    require(len(ids) == len(nodes), "节点 ID 重复")
    by_id = {n["id"]: n for n in nodes}
    for node in nodes:
        for key in ("title", "english", "summary", "learning_objectives", "sources"):
            require(node.get(key), f"{node['id']} 缺少 {key}")
        require(node["level"] in {"card", "topic"}, "未知粒度")
        if node["level"] == "topic":
            require(node["id"].startswith("topic:"), "细知识点 ID 必须带 topic: 前缀")
            require(node.get("group") in GROUP_PILLAR, "未知知识点分组")
            for item in node.get("pitfalls", []):
                require(isinstance(item, dict) and item.get("claim") and item.get("correction"), f"{node['id']} 误区缺少说法或纠正")
        require(set(node["pillars"]) <= set(PILLARS) and node["pillars"], "未知思维支柱")
        check = node.get("self_check", {})
        require(check.get("prompt") and check.get("answer") and check.get("status"), f"{node['id']} 缺少自测")
        for path in node["sources"]:
            public_file(root, path)
        for item in node["resources"]:
            public_file(root, item["path"])
            require(item["url"] == site_url(item["path"]), "资源 URL 不一致")
    seen = set()
    parents = {n["id"]: [] for n in nodes}
    for edge in graph["edges"]:
        a, b, kind = edge["source"], edge["target"], edge["type"]
        require(a in ids and b in ids, f"悬空引用: {a} → {b}")
        require(a != b, f"自环: {a}")
        require(by_id[a]["level"] == by_id[b]["level"], "先修/相关边不可混用两种粒度")
        key = (kind, a, b) if kind == "prerequisite" else (kind, *sorted((a, b)))
        require(key not in seen, f"重复关系: {key}")
        seen.add(key)
        require(kind in {"prerequisite", "related"}, f"未知关系: {kind}")
        require(edge.get("reason") and edge.get("sources") and edge.get("status"), "关系缺少解释或出处")
        for path in edge["sources"]:
            public_file(root, path)
        if kind == "prerequisite":
            require(edge.get("strength") in {"hard", "soft"}, "未知先修程度")
            parents[b].append(a)
    try:
        list(TopologicalSorter(parents).static_order())
    except CycleError as error:
        raise ValueError(f"先修关系存在循环: {error.args}") from error
    for link in graph["resource_links"]:
        require(link["source"] in ids and link["target"] in ids, "资源对应引用不存在")
        require(by_id[link["source"]]["level"] == "topic" and by_id[link["target"]]["level"] == "card", "资源对应必须从知识点指向卡片")
    topic_ids = {n["id"] for n in nodes if n["level"] == "topic"}
    contrast_ids = set()
    for item in graph["contrasts"]:
        require(item["id"].startswith("contrast:") and item["id"] not in contrast_ids, f"对照题 ID 无效或重复: {item['id']}")
        contrast_ids.add(item["id"])
        for key in ("prompt", "why", "boundary", "status"):
            require(item.get(key), f"{item['id']} 缺少 {key}")
        require(item.get("group") in GROUP_PILLAR, f"{item['id']} 未知对照题分组")
        options = item.get("options", [])
        require(2 <= len(options) <= 4 and len(set(options)) == len(options), f"{item['id']} 选项须为 2–4 个且不重复")
        require(set(options) <= topic_ids, f"{item['id']} 选项必须是知识点")
        require(item.get("answer") in options, f"{item['id']} 答案不在选项中")
    session_ids = {s["id"] for s in graph["sessions"]}
    require(len(session_ids) == len(graph["sessions"]), "实际课次重复")
    require([s["lecture"] for s in graph["sessions"]] == list(range(1, len(graph["sessions"]) + 1)), "讲次编号不连续")
    for node in nodes:
        require(node["session_ids"], f"{node['id']} 未映射到任何一讲")
        require(set(node["session_ids"]) <= session_ids, "未知实际课次")


def build_graph(root=ROOT):
    root = Path(root)
    base = root / "docs/knowledge-graph"
    checks_data = load_yaml(base / "card-checks.yaml")
    for name in ("card-checks.yaml", "topics.yaml", "relations.yaml", "sessions.yaml", "contrasts.yaml"):
        require(load_yaml(base / name).get("schema_version") == 1, f"不支持的数据版本: {name}")
    checks = checks_data["checks"]
    aliases, cards, nodes, edges, links = {}, {}, [], [], []
    input_paths = set()

    def resource(path):
        file = public_file(root, path)
        input_paths.add(path)
        kind = "卡片" if path.startswith("docs/cards/") else "实验" if "/labs/" in path else "演示" if "/visualizations/" in path else "代码" if "/examples/" in path else "阅读"
        label = file.stem
        if file.suffix == ".html":
            title = re.search(r"<title>(.*?)</title>", file.read_text(encoding="utf-8"), re.S | re.I)
            label = plain(title[1]) if title else label
        if file.suffix == ".md":
            heading = re.search(r"^# (.+)$", file.read_text(encoding="utf-8"), re.M)
            label = plain(heading[1]) if heading else file.parent.name
        return {"path": path, "url": site_url(path), "kind": kind, "title": label}

    for path in sorted((root / "docs/cards").glob("*.md")):
        if path.name == "README.md":
            continue
        public_file(root, path.relative_to(root).as_posix())
        text = path.read_text(encoding="utf-8")
        meta = yaml.safe_load(text.split("---", 2)[1])
        ident = meta.get("card_id", path.stem)
        for alias in (ident, path.stem):
            require(alias not in aliases or aliases[alias] == ident, f"卡片别名冲突: {alias}")
            aliases[alias] = ident
        require(ident not in cards, f"卡片 ID 重复: {ident}")
        cards[ident] = (path, text, meta)

    def resolve(value):
        require(value in aliases, f"未知卡片引用: {value}")
        return aliases[value]

    for ident, (path, text, meta) in cards.items():
        require(path.stem in checks, f"缺少卡片自测: {path.stem}")
        heading = re.search(r"^# (.+)$", text, re.M)[1]
        english = re.search(r"（([^）]+)）", heading)
        require(english, f"缺少英文名: {path}")
        sources = [path.relative_to(root).as_posix()]
        check = {**checks[path.stem], "status": checks_data["status"]}
        require(check["source"] == sources[0], f"自测来源不一致: {ident}")
        resources = list(sources)
        resources += [f"code/labs/{v}/README.md" for v in meta.get("labs", [])]
        resources += [f"docs/deep/{v}.md" for v in meta.get("related_deep", [])]
        resources += ["code/visualizations/" + (v if v.endswith(".html") else v + ".html") for v in meta.get("related_visualizations", [])]
        for target in re.findall(r"\[[^\]]*\]\(([^)]+)\)", text):
            if "code/examples/" in target:
                resources.append((path.parent / target).resolve().relative_to(root.resolve()).as_posix())
        pillars = meta.get("thinking_pillars", [meta.get("thinking_pillar")])
        pillars = ["课程入口" if p == "meta" else p for p in pillars]
        nodes.append(dict(id=ident, level="card", kind="anchor" if re.match(r"^\d{2}-", path.stem) else "semantic", title=meta["title"], english=english[1], aliases=meta.get("aliases", []), summary=summary(text), pillars=pillars, learning_objectives=meta["learning_objectives"], status=meta["status"], self_check=check, sources=sources, resources=[resource(v) for v in dict.fromkeys(resources)], session_ids=[]))
        for parent in meta.get("prerequisites", []):
            edges.append(dict(source=resolve(parent), target=ident, type="prerequisite", strength="hard", reason=f"来自《{meta['title']}》的 prerequisites 声明；原卡未逐条解释先修理由。", sources=sources, status=meta["status"], origin="card-metadata"))
    require(set(checks) == {p.stem for p, _, _ in cards.values()}, "卡片自测存在过期记录")
    related = {}
    for ident, (path, _, meta) in cards.items():
        for other in meta.get("related_cards", []):
            key = tuple(sorted((ident, resolve(other))))
            related.setdefault(key, []).append(path.relative_to(root).as_posix())
    for (a, b), sources in sorted(related.items()):
        edges.append(dict(source=a, target=b, type="related", reason="卡片标注的相关知识，可比较或拓展；不表示必备先修。", sources=sorted(set(sources)), status="ai-reviewed", origin="card-metadata"))

    topics = load_yaml(base / "topics.yaml")["topics"]
    by_id = {n["id"]: n for n in nodes}
    for topic in topics:
        card_ids = [resolve(v) for v in topic["cards"]]
        sources = [cards[c][0].relative_to(root).as_posix() for c in card_ids]
        node = dict(topic)
        node.update(level="topic", kind="concept", aliases=topic.get("aliases", []), pillars=[GROUP_PILLAR.get(topic.get("group"), "计算思维")], sources=sources, cards=card_ids, resources=[resource(p) for p in dict.fromkeys(sources + topic["resources"])], session_ids=[], self_check={**topic["self_check"], "status": topic["status"]})
        nodes.append(node)
        links.extend({"source": node["id"], "target": c, "type": "explained_by"} for c in card_ids)
    edges.extend(load_yaml(base / "relations.yaml")["relations"])

    schedule_path = "docs/course/schedule.md"
    schedule = (root / schedule_path).read_text(encoding="utf-8")
    rows = re.findall(r"^\|\s*\d+\s*\|\s*(\d\d-\d\d)\s+[^|]+\|\s*([^|]+)\|\s*([^|]*)\|", schedule, re.M)
    session_data = load_yaml(base / "sessions.yaml")
    session_mapping = {s["date"]: s for s in session_data["sessions"]}
    require(len(session_mapping) == len(session_data["sessions"]), "课次映射日期重复")
    require(set(session_mapping) == {"2026-" + date for date, _, _ in rows}, "课次映射与教学日历日期不一致")
    sessions = []
    # 只导出 19 讲实际授课；停课与小组项目课只做日期一致性校验，不进入复习视图。
    for date, title, content in rows:
        date = "2026-" + date
        item = session_mapping[date]
        require(item["kind"] in {"teaching", "project"}, "未知课次类型")
        require((item["kind"] == "project") == ("小组项目" in title), "项目课分类与日历不符")
        selected = [resolve(v) for v in item["cards"]]
        selected_topics = item.get("topics", [])
        require(set(selected_topics) <= {n["id"] for n in nodes if n["level"] == "topic"}, "未知课次知识点")
        if item["kind"] == "project" or "停课" in title:
            require(not selected and not selected_topics and not item.get("resources"), f"{date} 不是授课课次，不映射复习内容")
            continue
        resources = item.get("resources", [])
        for path in resources:
            require((root / path).exists() and path.startswith(LECTURE_RESOURCE_DIRS), f"{date} 资源不存在或不可运行: {path}")
        content = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", content).strip()
        sessions.append(dict(id="session:" + date, lecture=len(sessions) + 1, date=date, title=title.strip(), content=content, cards=selected, topics=selected_topics, resources=resources, source=schedule_path, mapping_status=session_data["status"]))
        for node in nodes:
            if node["id"] in selected or node["id"] in selected_topics:
                node["session_ids"].append("session:" + date)
    # 讲座之外的卡片不进入复习视图：只保留映射到某一讲的卡片，并同步裁剪关系与对应。
    kept = {n["id"] for n in nodes if n["level"] == "topic" or n["session_ids"]}
    for node in nodes:
        if node["level"] == "topic":
            dropped = {cards[c][0].relative_to(root).as_posix() for c in node["cards"] if c not in kept}
            node["cards"] = [c for c in node["cards"] if c in kept]
            require(node["cards"], f"{node['id']} 没有对应的授课卡片")
            node["sources"] = [s for s in node["sources"] if s not in dropped]
            node["resources"] = [r for r in node["resources"] if r["path"] not in dropped]
    nodes = [n for n in nodes if n["id"] in kept]
    edges = [e for e in edges if e["source"] in kept and e["target"] in kept]
    links = [l for l in links if l["target"] in kept]
    input_paths.add(schedule_path)
    input_paths.update(p.relative_to(root).as_posix() for p in base.glob("*.yaml"))
    input_paths.add("tools/build_knowledge_graph.py")
    graph = dict(schema_version=1, title="CS0502 课程知识图谱", pillars=PILLARS, nodes=nodes, edges=edges, resource_links=links, sessions=sessions, groups=[{"id": key, "title": title, "pillar": pillar} for key, title, pillar in GROUPS], contrasts=load_yaml(base / "contrasts.yaml")["contrasts"], session_mapping_note=session_data["note"], attribution={"inspiration": "https://github.com/withmarbleapp/os-taxonomy", "note": "借鉴知识点、先修关系与掌握证据的组织方法；内容及关系基于本课程材料独立编写。"}, input_sha256={p: hashlib.sha256((root / p).read_bytes()).hexdigest() for p in sorted(input_paths)})
    validate_graph(graph, root)
    return graph


def lecture_index(graph):
    """智能体使用的 19 讲单行索引：按实际讲次定位卡片、知识点与可运行资源。"""
    # 卡片输出文件名（不含 .md），智能体据此直接打开 docs/cards/<名>.md。
    card_file = {n["id"]: Path(n["sources"][0]).stem for n in graph["nodes"] if n["level"] == "card"}
    lines = []
    for s in graph["sessions"]:
        names = {key: [Path(p).name for p in s["resources"] if p.startswith(prefix)] for key, prefix in (("examples", "code/examples/"), ("labs", "code/labs/"), ("visualizations", "code/visualizations/"), ("figures", "figures/"))}
        item = dict(id=f"第{s['lecture']}讲", lecture=s["lecture"], date=s["date"][5:], title=s["title"], content=s["content"], cards=[card_file[c] for c in s["cards"]], topics=s["topics"], **names)
        lines.append(json.dumps(item, ensure_ascii=False, separators=(",", ":")))
    return "\n".join(lines) + "\n"


def write_graph(destination, root=ROOT):
    graph = build_graph(root)
    destination = Path(destination)
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(json.dumps(graph, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    return graph


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=ROOT / "website/src/assets/data/course-graph.json")
    parser.add_argument("--lecture-index", action="store_true", help=f"同时重写 {LECTURE_INDEX}")
    args = parser.parse_args()
    result = write_graph(args.output)
    if args.lecture_index:
        (ROOT / LECTURE_INDEX).write_text(lecture_index(result), encoding="utf-8")
    print(f"知识图谱：{len(result['nodes'])} 个节点，{len(result['edges'])} 条关系，{len(result['sessions'])} 次课")
