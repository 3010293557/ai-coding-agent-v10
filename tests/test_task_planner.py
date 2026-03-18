from __future__ import annotations

import sys
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from tools.task_planner import build_plan, render_markdown


class TaskPlannerTests(unittest.TestCase):
    def test_build_plan_contains_six_steps(self) -> None:
        plan = build_plan("为登录接口增加 JWT 校验")
        self.assertEqual(len(plan), 6)
        self.assertEqual(plan[0].title, "理解需求")
        self.assertIn("JWT", plan[0].objective)

    def test_render_markdown_contains_table(self) -> None:
        markdown = render_markdown(build_plan("修复测试失败"))
        self.assertIn("| ID | 步骤 | 目标 | 状态 |", markdown)
        self.assertIn("修复问题", markdown)


if __name__ == "__main__":
    unittest.main()

