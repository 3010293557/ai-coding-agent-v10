# Project Context

## 项目定位

本仓库用于提供一套 **Windows 优先、Codex CLI 可直接配合使用** 的 AI Coding Agent 工程模板。

核心目标：

- 让 `Codex CLI` 在真实项目里有清晰的行为约束
- 让 `Serena` 负责语义定位，减少盲读大文件
- 让测试成为每次代码修改后的固定环节
- 让高级能力以“可选增强”的方式逐步接入

## 当前目录职责

- `AGENTS.md`：AI 行为规则与流程约束
- `scripts/`：任务入口、测试循环、提交与 PR 脚本
- `tools/`：任务拆解、上下文构建、memory、轻量语义索引、git 分析
- `tests/`：对工具层的自动化测试
- `memory/`：历史 bug、模式和决策沉淀
- `docs/`：开发与排障说明

## 默认执行方式

- 命令行：`PowerShell`
- 任务入口：`scripts/ai_task.ps1`
- 测试入口：`scripts/run_tests.ps1`
- 语义索引：`tools/vector_index.py`
- 上下文拼装：`tools/context_builder.py`

## 当前默认测试命令

```powershell
python -m unittest discover -s tests -p test_*.py -v
```

## 需要你按真实项目修改的部分

当你把这套模板迁移到业务项目时，优先改这几处：

1. `PROJECT_CONTEXT.md` 中的目录职责与测试命令
2. `scripts/run_tests.ps1` 中的测试命令
3. `scripts/ai_task.ps1` 中的任务提示词
4. `.codex/config.toml` 中的模型与 MCP 配置
5. `tools/context_builder.py` 中的上下文拼装策略

## 关键原则

1. 先定位代码，再读代码
2. 一次只做一个逻辑改动
3. 每次改动后都运行测试
4. 自动化是辅助，不是替代判断
5. 核心稳定性优先于高级功能堆叠
