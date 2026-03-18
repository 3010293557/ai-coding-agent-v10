from __future__ import annotations

import argparse
from pathlib import Path

try:
    from tools.git_analyzer import read_recent_commits
    from tools.memory_store import MEMORY_FILES, search_memory
    from tools.vector_index import build_index, save_index, tokenize
    from tools.vector_search import search_index
except ImportError:  # pragma: no cover
    import sys

    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
    from tools.git_analyzer import read_recent_commits
    from tools.memory_store import MEMORY_FILES, search_memory
    from tools.vector_index import build_index, save_index, tokenize
    from tools.vector_search import search_index


def extract_keywords(task: str, max_keywords: int = 6) -> list[str]:
    keywords: list[str] = []
    for token in tokenize(task):
        if token in keywords or len(token) < 2:
            continue
        keywords.append(token)
        if len(keywords) >= max_keywords:
            break
    return keywords or [task.strip()]


def ensure_index(repo_root: Path, index_path: Path, build_if_missing: bool) -> bool:
    if index_path.exists():
        return True
    if not build_if_missing:
        return False
    index = build_index(repo_root)
    save_index(index, index_path)
    return True


def collect_memory_hints(
    memory_root: Path,
    keywords: list[str],
    total_limit: int = 6,
) -> list[dict]:
    results: list[dict] = []
    seen: set[tuple[str, str, str]] = set()
    for memory_name in MEMORY_FILES:
        for keyword in keywords:
            for entry in search_memory(memory_root, memory_name, keyword):
                key = (entry.memory, entry.created_at, entry.title)
                if key in seen:
                    continue
                seen.add(key)
                results.append(
                    {
                        "memory": entry.memory,
                        "created_at": entry.created_at,
                        "title": entry.title,
                        "body": " ".join(entry.body.split())[:160],
                    }
                )
                if len(results) >= total_limit:
                    return results
    return results


def collect_code_hints(index_path: Path, task: str, top_k: int = 4) -> list[dict]:
    if not index_path.exists():
        return []
    return search_index(index_path, task, top_k=top_k)


def render_memory_table(memory_hints: list[dict]) -> str:
    if not memory_hints:
        return "- 无命中 memory，可按当前任务直接分析代码。"
    lines = [
        "| 类型 | 时间 | 标题 | 摘要 |",
        "| --- | --- | --- | --- |",
    ]
    for item in memory_hints:
        lines.append(
            f"| {item['memory']} | {item['created_at']} | {item['title']} | {item['body']} |"
        )
    return "\n".join(lines)


def render_code_table(code_hints: list[dict]) -> str:
    if not code_hints:
        return "- 无索引命中，可退回 Serena / ripgrep。"
    lines = [
        "| 路径 | 行号 | 分数 | 预览 |",
        "| --- | --- | --- | --- |",
    ]
    for item in code_hints:
        line_range = f"{item['start_line']}-{item['end_line']}"
        lines.append(
            f"| {item['path']} | {line_range} | {item['score']} | {item['preview']} |"
        )
    return "\n".join(lines)


def render_commit_list(commits: list[dict]) -> str:
    if not commits:
        return "- 当前目录不是 git 仓库，或暂无提交历史。"
    return "\n".join(
        f"- {commit['date']} `{commit['hash'][:7]}` {commit['subject']}"
        for commit in commits
    )


def build_context(
    task: str,
    repo_root: Path,
    memory_root: Path,
    index_path: Path,
    build_index_if_missing: bool = False,
    top_k: int = 4,
    commit_limit: int = 3,
) -> str:
    keywords = extract_keywords(task)
    ensure_index(repo_root, index_path, build_index_if_missing)
    memory_hints = collect_memory_hints(memory_root, keywords)
    code_hints = collect_code_hints(index_path, task, top_k=top_k)
    commits = read_recent_commits(repo_root, limit=commit_limit)

    lines = [
        "## Execution Contract",
        "- 搜索顺序：Serena symbol -> Serena references -> vector search -> ripgrep -> direct file read",
        "- 修改原则：最小修改、单逻辑改动、不要修改无关模块",
        "- 验证原则：修改后必须运行测试；失败则修复并重跑",
        "",
        "## Memory Hints",
        render_memory_table(memory_hints),
        "",
        "## Code Hints",
        render_code_table(code_hints),
        "",
        "## Recent Git History",
        render_commit_list(commits),
        "",
        "## Task Keywords",
        "- " + ", ".join(keywords),
    ]
    return "\n".join(lines)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="构建 AI 任务上下文。")
    parser.add_argument("--task", required=True, help="任务描述")
    parser.add_argument("--repo-root", default=".", help="仓库根目录")
    parser.add_argument("--memory-root", default="memory", help="memory 目录")
    parser.add_argument("--index-path", default=".ai/index.json", help="索引文件路径")
    parser.add_argument("--top-k", type=int, default=4, help="代码提示数量")
    parser.add_argument("--commit-limit", type=int, default=3, help="最近提交数量")
    parser.add_argument(
        "--build-index-if-missing",
        action="store_true",
        help="索引缺失时自动构建",
    )
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    context = build_context(
        task=args.task,
        repo_root=Path(args.repo_root).resolve(),
        memory_root=Path(args.memory_root).resolve(),
        index_path=Path(args.index_path).resolve(),
        build_index_if_missing=args.build_index_if_missing,
        top_k=args.top_k,
        commit_limit=args.commit_limit,
    )
    print(context)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
