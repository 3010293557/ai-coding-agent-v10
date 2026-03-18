from __future__ import annotations

import argparse
import json
import math
from collections import Counter
from pathlib import Path

try:
    from tools.vector_index import tokenize
except ImportError:  # pragma: no cover
    import sys

    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
    from tools.vector_index import tokenize


def load_index(index_path: Path) -> dict:
    return json.loads(index_path.read_text(encoding="utf-8"))


def score_entry(query_counts: Counter[str], entry: dict) -> float:
    token_counts = entry.get("token_counts", {})
    dot = sum(query_counts[token] * token_counts.get(token, 0) for token in query_counts)
    query_norm = math.sqrt(sum(count * count for count in query_counts.values())) or 1.0
    entry_norm = entry.get("norm", 1.0) or 1.0
    score = dot / (query_norm * entry_norm)

    path = entry.get("path", "").lower()
    for token in query_counts:
        if token in path:
            score += 0.05
    if path.startswith("src/") or path.startswith("src\\"):
        score += 0.08
    if path.startswith("tools/") or path.startswith("tools\\"):
        score += 0.05
    if path.startswith("scripts/") or path.startswith("scripts\\"):
        score += 0.04
    if path.startswith("tests/") or path.startswith("tests\\"):
        score -= 0.04
    return score


def search_index(index_path: Path, query: str, top_k: int = 5, min_score: float = 0.01) -> list[dict]:
    query_counts = Counter(tokenize(query))
    if not query_counts:
        return []
    index = load_index(index_path)
    scored = []
    for entry in index.get("entries", []):
        score = score_entry(query_counts, entry)
        if score >= min_score:
            scored.append({**entry, "score": round(score, 4)})
    scored.sort(key=lambda item: (-item["score"], item["path"], item["start_line"]))
    return scored[:top_k]


def render_results(results: list[dict]) -> str:
    if not results:
        return "未命中任何结果。"
    lines = ["| 路径 | 行号 | 分数 | 预览 |", "| --- | --- | --- | --- |"]
    for item in results:
        line_range = f"{item['start_line']}-{item['end_line']}"
        lines.append(
            f"| {item['path']} | {line_range} | {item['score']} | {item['preview']} |"
        )
    return "\n".join(lines)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="搜索轻量语义索引。")
    parser.add_argument("query", help="查询语句")
    parser.add_argument("--index", default=".ai/index.json", help="索引文件路径")
    parser.add_argument("--top-k", type=int, default=5, help="返回结果数量")
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    results = search_index(Path(args.index), args.query, top_k=args.top_k)
    print(render_results(results))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
