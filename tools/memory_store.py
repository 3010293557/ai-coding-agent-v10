from __future__ import annotations

import argparse
from dataclasses import dataclass
from datetime import datetime
from pathlib import Path


MEMORY_FILES = {
    "bugs": "bugs.md",
    "patterns": "patterns.md",
    "decisions": "decisions.md",
}


@dataclass(frozen=True)
class MemoryEntry:
    memory: str
    title: str
    body: str
    created_at: str


def resolve_memory_path(memory_root: Path, memory_name: str) -> Path:
    if memory_name not in MEMORY_FILES:
        raise ValueError(f"未知 memory 类型: {memory_name}")
    memory_root.mkdir(parents=True, exist_ok=True)
    return memory_root / MEMORY_FILES[memory_name]


def append_entry(
    memory_root: Path,
    memory_name: str,
    title: str,
    body: str,
    created_at: str | None = None,
) -> Path:
    memory_path = resolve_memory_path(memory_root, memory_name)
    timestamp = created_at or datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    block = (
        f"## {timestamp} | {title.strip()}\n\n"
        f"{body.strip()}\n\n"
        "---\n"
    )
    with memory_path.open("a", encoding="utf-8") as handle:
        handle.write(block)
    return memory_path


def read_memory(memory_root: Path, memory_name: str) -> str:
    memory_path = resolve_memory_path(memory_root, memory_name)
    if not memory_path.exists():
        return ""
    return memory_path.read_text(encoding="utf-8")


def search_memory(memory_root: Path, memory_name: str, keyword: str) -> list[MemoryEntry]:
    content = read_memory(memory_root, memory_name)
    if not content.strip():
        return []

    results: list[MemoryEntry] = []
    blocks = [block.strip() for block in content.split("---") if block.strip()]
    lowered_keyword = keyword.lower()
    for block in blocks:
        lines = block.splitlines()
        if not lines:
            continue
        header = lines[0].strip()
        body = "\n".join(lines[2:]).strip() if len(lines) > 2 else ""
        if lowered_keyword and lowered_keyword not in block.lower():
            continue
        timestamp, _, title = header.replace("## ", "", 1).partition(" | ")
        results.append(
            MemoryEntry(
                memory=memory_name,
                title=title or "未命名条目",
                body=body,
                created_at=timestamp,
            )
        )
    return results


def list_memory(memory_root: Path, memory_name: str) -> list[MemoryEntry]:
    return search_memory(memory_root, memory_name, keyword="")


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="管理 AI Coding Agent memory。")
    parser.add_argument("--memory-root", default="memory", help="memory 目录")

    subparsers = parser.add_subparsers(dest="command", required=True)

    add_parser = subparsers.add_parser("add", help="添加条目")
    add_parser.add_argument("memory_name", choices=tuple(MEMORY_FILES))
    add_parser.add_argument("title")
    add_parser.add_argument("body")

    list_parser = subparsers.add_parser("list", help="列出条目")
    list_parser.add_argument("memory_name", choices=tuple(MEMORY_FILES))

    search_parser = subparsers.add_parser("search", help="搜索条目")
    search_parser.add_argument("memory_name", choices=tuple(MEMORY_FILES))
    search_parser.add_argument("keyword")

    return parser.parse_args()


def main() -> int:
    args = parse_args()
    memory_root = Path(args.memory_root)

    if args.command == "add":
        path = append_entry(memory_root, args.memory_name, args.title, args.body)
        print(f"已写入: {path}")
        return 0

    if args.command == "list":
        for entry in list_memory(memory_root, args.memory_name):
            print(f"- [{entry.created_at}] {entry.title}")
        return 0

    if args.command == "search":
        for entry in search_memory(memory_root, args.memory_name, args.keyword):
            print(f"- [{entry.created_at}] {entry.title}")
        return 0

    return 1


if __name__ == "__main__":
    raise SystemExit(main())
