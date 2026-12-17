"""每次 MkDocs 构建前，从课程源文件重新生成公开图谱。"""
import importlib.util
from pathlib import Path


def on_pre_build(config):
    root = Path(__file__).resolve().parents[1]
    spec = importlib.util.spec_from_file_location("course_graph_builder", root / "tools/build_knowledge_graph.py")
    builder = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(builder)
    builder.write_graph(Path(config["docs_dir"]) / "assets/data/course-graph.json", root)
