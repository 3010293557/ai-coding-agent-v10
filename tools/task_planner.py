from __future__ import annotations

import argparse
import json
from dataclasses import asdict, dataclass


@dataclass(frozen=True)
class PlanStep:
    id: int
    title: str
    objective: str
    status: str = "pending"


DEFAULT_TITLES = [
    "理解需求",
    "定位代码",
    "设计修改",
    "实现修改",
    "运行测试",
    "修复问题",
]


def normalize_task(task: str) -> str:
    normalized = " ".join(task.split())
    if not normalized:
        raise ValueError("task 不能为空")
    return normalized


def build_plan(task: str) -> list[PlanStep]:
    normalized_task = normalize_task(task)
    return [
        PlanStep(
            id=index,
            title=title,
            objective=f"{title}：{normalized_task}",
        )
        for index, title in enumerate(DEFAULT_TITLES, start=1)
    ]


def render_text(plan: list[PlanStep]) -> str:
    lines = ["Task Breakdown:", ""]
    lines.extend(f"{step.id}. {step.title} - {step.objective}" for step in plan)
    return "\n".join(lines)


def render_markdown(plan: list[PlanStep]) -> str:
    lines = [
        "| ID | 步骤 | 目标 | 状态 |",
        "| --- | --- | --- | --- |",
    ]
    lines.extend(
        f"| {step.id} | {step.title} | {step.objective} | {step.status} |"
        for step in plan
    )
    return "\n".join(lines)


def render_json(plan: list[PlanStep]) -> str:
    return json.dumps([asdict(step) for step in plan], ensure_ascii=False, indent=2)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="生成 AI Coding V3 任务拆解。")
    parser.add_argument("--task", required=True, help="要执行的任务描述")
    parser.add_argument(
        "--format",
        choices=("text", "markdown", "json"),
        default="text",
        help="输出格式",
    )
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    plan = build_plan(args.task)
    if args.format == "markdown":
        print(render_markdown(plan))
    elif args.format == "json":
        print(render_json(plan))
    else:
        print(render_text(plan))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
