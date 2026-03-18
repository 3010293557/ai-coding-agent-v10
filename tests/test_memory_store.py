from __future__ import annotations

import sys
import tempfile
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from tools.memory_store import append_entry, search_memory


class MemoryStoreTests(unittest.TestCase):
    def test_append_and_search_entry(self) -> None:
        with tempfile.TemporaryDirectory() as temp_dir:
            memory_root = Path(temp_dir) / "memory"
            append_entry(
                memory_root,
                "bugs",
                "修复缓存 Key 冲突",
                "原因是 user_id 与 tenant_id 没有同时进入 key。",
                created_at="2025-01-01 10:00:00",
            )

            results = search_memory(memory_root, "bugs", "tenant")
            self.assertEqual(len(results), 1)
            self.assertEqual(results[0].title, "修复缓存 Key 冲突")


if __name__ == "__main__":
    unittest.main()

