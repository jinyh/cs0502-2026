"""知识图谱的课程覆盖、路径语义、构建一致性及失败场景。"""
from copy import deepcopy
import importlib.util
import json
import os
from pathlib import Path
import shutil
import subprocess

import pytest
import yaml

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("graph_builder", ROOT / "tools/build_knowledge_graph.py")
builder = importlib.util.module_from_spec(spec)
spec.loader.exec_module(builder)


@pytest.fixture(scope="module")
def graph():
    return builder.build_graph()


def parents(graph, target, hard_only=False):
    found, pending = set(), [target]
    while pending:
        node = pending.pop()
        for edge in graph["edges"]:
            if edge["type"] == "prerequisite" and edge["target"] == node and (not hard_only or edge["strength"] == "hard"):
                if edge["source"] not in found:
                    found.add(edge["source"])
                    pending.append(edge["source"])
    return found


def test_full_course_coverage_and_legacy_identifiers(graph):
    cards = [n for n in graph["nodes"] if n["level"] == "card"]
    assert len(cards) == 38
    assert sum(n["kind"] == "anchor" for n in cards) == 21
    assert not {"ai-security", "distributed-systems", "hci-accessibility", "ext-search-hashing"} & {n["id"] for n in cards}
    ids = {n["id"] for n in cards}
    assert "algorithm-complexity" in ids and "ext-complexity" not in ids
    assert "boolean-logic" in ids and "ext-logic-boolean" not in ids
    assert "08-turing-machine" in ids
    assert len([n for n in graph["nodes"] if n["level"] == "topic"]) == 83
    prerequisites = [e for e in graph["edges"] if e["type"] == "prerequisite" and e.get("origin") == "card-metadata"]
    assert len(prerequisites) == 60
    for node in cards:
        assert node["self_check"]["status"] == "needs-review"


def test_teaching_paths_do_not_turn_suggestions_or_resources_into_requirements(graph):
    assert {"topic:queue", "topic:graph-representation"} <= parents(graph, "topic:bfs", True)
    assert {"topic:stack", "topic:graph-representation"} <= parents(graph, "topic:dfs", True)
    assert "topic:recursion" not in parents(graph, "topic:dfs", True)
    assert "topic:heap" not in parents(graph, "topic:dijkstra", True)
    assert "topic:heap" in parents(graph, "topic:dijkstra")
    assert "stack-queue" not in parents(graph, "topic:bfs")
    assert {"topic:tm-configuration", "topic:tm-transition"} <= parents(graph, "topic:tm-addition", True)
    by_id = {n["id"]: n for n in graph["nodes"]}
    assert "非负权" in by_id["topic:dijkstra"]["summary"]
    assert "未观察到停机" in by_id["topic:halting"]["self_check"]["answer"]


def test_graph_follows_the_nineteen_lectures(graph):
    assert [s["lecture"] for s in graph["sessions"]] == list(range(1, 20))
    dates = [s["date"] for s in graph["sessions"]]
    assert "2026-11-16" not in dates and "2026-12-24" not in dates and "2026-12-28" not in dates
    assert "blueprint" not in graph and not any("blueprint_refs" in n for n in graph["nodes"])
    assert all(n["session_ids"] for n in graph["nodes"])
    assert not any(e["source"].startswith("session:") or e["target"].startswith("session:") for e in graph["edges"])
    by_id = {n["id"]: n for n in graph["nodes"]}
    assert by_id["topic:bfs"]["session_ids"] == ["session:2026-10-12"]


def test_build_is_byte_reproducible_and_tracks_inputs(tmp_path):
    first, second = tmp_path / "first.json", tmp_path / "second.json"
    graph = builder.write_graph(first)
    builder.write_graph(second)
    assert first.read_bytes() == second.read_bytes()
    assert len(graph["input_sha256"]) > 46
    assert "docs/course/schedule.md" in graph["input_sha256"]
    assert all(not p.startswith(("reference/", "LectureNotes/", "student-work/")) for p in graph["input_sha256"])


@pytest.mark.parametrize("mutation, message", [
    (lambda g: g["nodes"].append(deepcopy(g["nodes"][0])), "ID 重复"),
    (lambda g: g["edges"][0].update(source="missing"), "悬空"),
    (lambda g: g["edges"][0].update(source=g["edges"][0]["target"]), "自环"),
    (lambda g: g["edges"].append(deepcopy(g["edges"][0])), "重复关系"),
    (lambda g: g["edges"][0].update(source="topic:bfs"), "粒度"),
    (lambda g: g["nodes"][0]["self_check"].update(answer=""), "自测"),
])
def test_invalid_graph_is_rejected(graph, mutation, message):
    broken = deepcopy(graph)
    mutation(broken)
    with pytest.raises(ValueError, match=message):
        builder.validate_graph(broken)


def test_cycle_reports_a_failure(graph):
    broken = deepcopy(graph)
    edge = next(e for e in broken["edges"] if e["type"] == "prerequisite")
    broken["edges"].append({**edge, "source": edge["target"], "target": edge["source"]})
    with pytest.raises(ValueError, match="循环"):
        builder.validate_graph(broken)


@pytest.mark.parametrize("path", ["reference/private.md", "LectureNotes/README.md", "docs/cards/../../reference/private.md", "/etc/passwd", "https://example.com/data", "docs/cards/missing.md"])
def test_public_sources_are_allowlisted(path):
    with pytest.raises(ValueError):
        builder.public_file(ROOT, path)


def test_source_symlink_cannot_escape_public_directories(tmp_path):
    (tmp_path / "docs/cards").mkdir(parents=True)
    (tmp_path / "reference").mkdir()
    private = tmp_path / "reference/test.md"
    private.write_text("test fixture")
    (tmp_path / "docs/cards/link.md").symlink_to(private)
    with pytest.raises(ValueError, match="非公开位置"):
        builder.public_file(tmp_path, "docs/cards/link.md")


def test_unknown_topic_group_is_rejected(graph):
    broken = deepcopy(graph)
    next(n for n in broken["nodes"] if n["level"] == "topic")["group"] = "typo"
    with pytest.raises(ValueError, match="分组"):
        builder.validate_graph(broken)


def test_site_urls_support_markdown_and_raw_resources():
    assert builder.site_url("docs/cards/stack-queue.md") == "docs/cards/stack-queue/"
    assert builder.site_url("code/labs/lab-02-graph/README.md") == "code/labs/lab-02-graph/"
    assert builder.site_url("code/visualizations/graph_search.html") == "code/visualizations/graph_search.html"


def test_drift_in_calendar_mapping_is_rejected(tmp_path):
    fixture = tmp_path / "repo"
    for relative in ["docs/cards", "docs/curriculum", "docs/course", "docs/knowledge-graph", "docs/deep", "code/examples", "code/labs", "code/visualizations", "tools"]:
        shutil.copytree(ROOT / relative, fixture / relative)
    path = fixture / "docs/knowledge-graph/sessions.yaml"
    data = yaml.safe_load(path.read_text())
    data["sessions"][0]["date"] = "2026-09-15"
    path.write_text(yaml.safe_dump(data, allow_unicode=True))
    with pytest.raises(ValueError, match="日期不一致"):
        builder.build_graph(fixture)


def test_frontend_pure_logic_with_generated_course_data(tmp_path, graph):
    node = shutil.which("node")
    if not node:
        pytest.skip("Node 不可用；浏览器检查需另行执行")
    data = tmp_path / "graph.json"
    data.write_text(json.dumps(graph, ensure_ascii=False))
    subprocess.run([node, "--test", str(ROOT / "tests/knowledge_graph.test.mjs")], env={**os.environ, "COURSE_GRAPH_TEST_DATA": str(data)}, check=True, capture_output=True, text=True)


@pytest.mark.parametrize("mutation, message", [
    (lambda g: next(n for n in g["nodes"] if n["level"] == "topic").update(pitfalls=[{"claim": "只有说法"}]), "误区"),
    (lambda g: g["contrasts"].append({"id": "contrast:x", "group": "graphs", "prompt": "p", "why": "w", "boundary": "b", "status": "needs-review", "options": ["topic:bfs", "topic:dfs"], "answer": "topic:dijkstra"}), "答案不在选项"),
    (lambda g: g["contrasts"].append({"id": "contrast:x", "group": "graphs", "prompt": "p", "why": "w", "boundary": "b", "status": "needs-review", "options": ["topic:bfs", "stack-queue"], "answer": "topic:bfs"}), "选项必须是知识点"),
    (lambda g: g["contrasts"].append({"id": "contrast:x", "group": "graphs", "prompt": "p", "why": "", "boundary": "b", "status": "needs-review", "options": ["topic:bfs", "topic:dfs"], "answer": "topic:bfs"}), "缺少 why"),
])
def test_review_materials_are_validated(graph, mutation, message):
    broken = deepcopy(graph)
    mutation(broken)
    with pytest.raises(ValueError, match=message):
        builder.validate_graph(broken)


def test_topic_groups_follow_teaching_sessions(graph):
    groups = {g["id"]: g for g in graph["groups"]}
    topics = [n for n in graph["nodes"] if n["level"] == "topic"]
    for node in topics:
        assert node["pillars"] == [groups[node["group"]]["pillar"]]
        assert node["session_ids"], f"{node['id']} 未映射到实际课次"
    for item in graph["contrasts"]:
        assert item["answer"] in item["options"] and item["status"] == "needs-review"
