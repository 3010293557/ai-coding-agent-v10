from __future__ import annotations

import sys
import tempfile
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from tools.vector_index import build_index, save_index
from tools.vector_search import search_index


class VectorToolsTests(unittest.TestCase):
    def test_build_and_search_index(self) -> None:
        with tempfile.TemporaryDirectory() as temp_dir:
            source_root = Path(temp_dir) / "src"
            source_root.mkdir(parents=True, exist_ok=True)

            (source_root / "user_service.py").write_text(
                "def get_user_cache_key(user_id):\n    return f'cache:user:{user_id}'\n",
                encoding="utf-8",
            )
            (source_root / "payment_service.py").write_text(
                "def charge_order(order_id):\n    return order_id\n",
                encoding="utf-8",
            )

            index = build_index(source_root)
            index_path = Path(temp_dir) / "index.json"
            save_index(index, index_path)

            results = search_index(index_path, "user cache key", top_k=3)
            self.assertTrue(results)
            self.assertEqual(results[0]["path"], "user_service.py")


if __name__ == "__main__":
    unittest.main()

