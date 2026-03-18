from __future__ import annotations

import argparse
import json
import math
import re
from collections import Counter
from datetime import datetime
from pathlib import Path


CODE_SUFFIXES = {
    ".py",
    ".ps1",
    ".js",
    ".ts",
    ".tsx",
    ".jsx",
    ".java",
    ".go",
    ".rs",
    ".rb",
    ".php",
    ".sh",
}
SKIP_DIRS = {".git", ".venv", "node_modules", "dist", "build", "__pycache__"}
TOKEN_RE = re.compile(r"[A-Za-z_][A-Za-z0-9_]{1,}|[\u4e00-\u9fff]{2,}")


def tokenize(text: str) -> list[str]:
    return [token.lower() for token in TOKEN_RE.findall(text)]


def chunk_lines(text: str, max_lines: int = 80, max_chars: int = 4000) -> list[tuple[int, int, str]]:
    chunks: list[tuple[int, int, str]] = []
    lines = text.splitlines()
    start = 0
    while start < len(lines):
        current_lines: list[str] = []
        current_chars = 0
        end = start
        while end < len(lines):
            line = lines[end]
            projected = current_chars + len(line) + 1
            if current_lines and (projected > max_chars or len(current_lines) >= max_lines):
                break
            current_lines.append(line)
            current_chars = projected
            end += 1
        chunk_text = "\n".join(current_lines).strip()
        if chunk_text:
            chunks.append((start + 1, end, chunk_text))
        start = end
    return chunks


def should_index(path: Path) -> bool:
    if path.suffix.lower() not in CODE_SUFFIXES:
        return False
    return not any(part in SKIP_DIRS for part in path.parts)


def build_index(source_dir: Path) -> dict:
    source_dir = source_dir.resolve()
    entries = []
    for path in sorted(source_dir.rglob("*")):
        if not path.is_file() or not should_index(path):
            continue
        content = path.read_text(encoding="utf-8", errors="ignore")
        for chunk_id, (start_line, end_line, chunk) in enumerate(chunk_lines(content), start=1):
            token_counts = Counter(tokenize(chunk))
            norm = math.sqrt(sum(count * count for count in token_counts.values())) or 1.0
            preview = " ".join(line.strip() for line in chunk.splitlines()[:3]).strip()
            entries.append(
                {
                    "path": str(path.relative_to(source_dir)),
                    "chunk_id": chunk_id,
                    "start_line": start_line,
                    "end_line": end_line,
                    "token_counts": dict(token_counts),
                    "norm": norm,
                    "preview": preview[:240],
                }
            )
    return {
        "generated_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "source_dir": str(source_dir),
        "entry_count": len(entries),
        "entries": entries,
    }


def save_index(index: dict, output_path: Path) -> Path:
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(json.dumps(index, ensure_ascii=False, indent=2), encoding="utf-8")
    return output_path


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="构建轻量语义索引。")
    parser.add_argument("--source", default=".", help="需要索引的目录")
    parser.add_argument("--output", default=".ai/index.json", help="索引输出路径")
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    index = build_index(Path(args.source))
    path = save_index(index, Path(args.output))
    print(f"Indexed {index['entry_count']} chunks -> {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
