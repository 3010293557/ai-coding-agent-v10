from __future__ import annotations

import sys
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from tools.git_analyzer import build_commit_message, infer_change_type


class GitAnalyzerTests(unittest.TestCase):
    def test_docs_change_type(self) -> None:
        self.assertEqual(infer_change_type(["README.md", "docs/DEBUGGING.md"]), "docs")

    def test_commit_message_for_tooling(self) -> None:
        message = build_commit_message(["tools/task_planner.py", "scripts/run_tests.ps1"], scope="agent")
        self.assertEqual(message, "chore(agent): update agent automation tooling")


if __name__ == "__main__":
    unittest.main()
