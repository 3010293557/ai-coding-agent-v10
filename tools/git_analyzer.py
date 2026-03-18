from __future__ import annotations

import argparse
import subprocess
from pathlib import Path


DOC_MARKERS = ("docs/",)


def run_git(repo_root: Path, *args: str) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        ["git", *args],
        cwd=repo_root,
        capture_output=True,
        text=True,
        encoding="utf-8",
    )


def is_git_repo(repo_root: Path) -> bool:
    result = run_git(repo_root, "rev-parse", "--is-inside-work-tree")
    return result.returncode == 0


def get_changed_files(repo_root: Path) -> list[str]:
    if not is_git_repo(repo_root):
        return []
    result = run_git(repo_root, "status", "--porcelain")
    if result.returncode != 0:
        return []
    changed_files = []
    for line in result.stdout.splitlines():
        if len(line) < 4:
            continue
        changed_files.append(line[3:].strip())
    return changed_files


def infer_change_type(paths: list[str]) -> str:
    if not paths:
        return "chore"
    normalized = [path.replace("\\", "/") for path in paths]
    if all(path.endswith(".md") or path.startswith(DOC_MARKERS) for path in normalized):
        return "docs"
    if any(path.startswith("tests/") for path in normalized):
        return "test"
    if any(path.startswith("src/") for path in normalized):
        return "feat"
    if any(path.startswith("tools/") or path.startswith("scripts/") for path in normalized):
        return "chore"
    return "chore"


def summarize_paths(paths: list[str]) -> str:
    normalized = [path.replace("\\", "/") for path in paths]
    if not normalized:
        return "update project files"
    if all(path.endswith(".md") for path in normalized):
        return "refresh project documentation"
    if any(path.startswith("tests/") for path in normalized):
        return "refresh automated checks"
    if any(path.startswith("tools/") or path.startswith("scripts/") for path in normalized):
        return "update agent automation tooling"
    if any(path.startswith("src/") for path in normalized):
        return "implement source changes"
    return "update project files"


def build_commit_message(paths: list[str], scope: str = "agent") -> str:
    change_type = infer_change_type(paths)
    summary = summarize_paths(paths)
    return f"{change_type}({scope}): {summary}"


def read_recent_commits(repo_root: Path, limit: int = 5) -> list[dict]:
    if not is_git_repo(repo_root):
        return []
    result = run_git(
        repo_root,
        "log",
        f"-n{limit}",
        "--date=short",
        "--pretty=format:%H%x09%ad%x09%s",
    )
    if result.returncode != 0:
        return []
    commits = []
    for line in result.stdout.splitlines():
        commit_hash, commit_date, subject = line.split("\t", maxsplit=2)
        commits.append({"hash": commit_hash, "date": commit_date, "subject": subject})
    return commits


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="分析 git 历史与变更。")
    parser.add_argument("--repo", default=".", help="仓库根目录")

    subparsers = parser.add_subparsers(dest="command", required=True)

    suggest_parser = subparsers.add_parser("suggest", help="生成 commit message")
    suggest_parser.add_argument("--scope", default="agent")

    recent_parser = subparsers.add_parser("recent", help="查看最近提交")
    recent_parser.add_argument("--limit", type=int, default=5)

    return parser.parse_args()


def main() -> int:
    args = parse_args()
    repo_root = Path(args.repo).resolve()
    if args.command == "suggest":
        print(build_commit_message(get_changed_files(repo_root), scope=args.scope))
        return 0

    if args.command == "recent":
        commits = read_recent_commits(repo_root, limit=args.limit)
        for commit in commits:
            print(f"- {commit['date']} {commit['hash'][:7]} {commit['subject']}")
        return 0

    return 1


if __name__ == "__main__":
    raise SystemExit(main())
