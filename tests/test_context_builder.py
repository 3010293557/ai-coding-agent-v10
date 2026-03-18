from __future__ import annotations

import sys
import tempfile
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from tools.context_builder import build_context
from tools.memory_store import append_entry
from tools.vector_index import build_index, save_index


class ContextBuilderTests(unittest.TestCase):
    def test_build_context_contains_memory_and_code_hints(self) -> None:
        with tempfile.TemporaryDirectory() as temp_dir:
            repo_root = Path(temp_dir) / "repo"
            repo_root.mkdir(parents=True, exist_ok=True)
            memory_root = repo_root / "memory"
            source_root = repo_root / "src"
            source_root.mkdir(parents=True, exist_ok=True)

            append_entry(
                memory_root,
                "bugs",
                "修复 JWT 缺失问题",
                "登录接口缺少 JWT 校验，曾导致匿名访问。",
                created_at="2025-01-01 10:00:00",
            )
            (source_root / "auth_service.py").write_text(
                "def validate_jwt(token):\n    return token.startswith('jwt:')\n",
                encoding="utf-8",
            )

            index_path = repo_root / ".ai" / "index.json"
            save_index(build_index(repo_root), index_path)

            context = build_context(
                task="为登录接口增加 jwt 校验",
                repo_root=repo_root,
                memory_root=memory_root,
                index_path=index_path,
            )

            self.assertIn("## Memory Hints", context)
            self.assertIn("修复 JWT 缺失问题", context)
            self.assertIn("auth_service.py", context)


if __name__ == "__main__":
    unittest.main()
