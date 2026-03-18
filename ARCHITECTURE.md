# Architecture

## 1. 设计目标

这套实现不是追求“最复杂”，而是追求：

```text
稳定 coding > 快速 coding > 炫技 automation
```

它保留了 V3 工程设计文档的主干，但把真正影响稳定性的部分放到核心层：

- `Codex CLI`：推理与执行
- `AGENTS.md`：行为约束
- `Serena`：语义级代码定位
- `tests`：验证闭环

## 2. 分层结构

```text
User Task
  ↓
scripts/ai_task.ps1
  ↓
tools/task_planner.py
  ↓
tools/context_builder.py
  ↓
Codex CLI
  ↓
Serena / ripgrep / 轻量索引
  ↓
代码修改
  ↓
scripts/run_tests.ps1
  ↓
scripts/auto_test_loop.ps1
  ↓
scripts/auto_commit.ps1 / scripts/auto_pr.ps1
```

## 3. 核心层与增强层

| 层级 | 组件 | 是否必需 | 说明 |
| --- | --- | --- | --- |
| 核心 | `Codex CLI` | 是 | 负责推理、修改、执行任务 |
| 核心 | `AGENTS.md` | 是 | 限制行为、收敛任务范围 |
| 核心 | `Serena` | 是 | 语义定位优先级最高 |
| 核心 | `scripts/run_tests.ps1` | 是 | 统一测试入口 |
| 核心 | `tools/task_planner.py` | 是 | 把任务拆成可执行步骤 |
| 核心 | `tools/context_builder.py` | 是 | 在任务执行前拼装 memory / vector / git 上下文 |
| 增强 | `tools/vector_index.py` | 否 | 轻量语义搜索补充层 |
| 增强 | `tools/memory_store.py` | 否 | 记录 bugs / patterns / decisions |
| 增强 | `scripts/auto_commit.ps1` | 否 | Git 自动提交辅助 |
| 增强 | `scripts/auto_pr.ps1` | 否 | GitHub PR 创建辅助 |

## 4. 为什么不用一开始就上“全自动平台”

因为历史分析已经说明：

- 一开始把 `vector + memory + auto commit + auto PR + docker + tree-sitter` 全堆上去
- 会导致配置重、调试难、边界不清
- 结果通常不是更稳，而是更难用

所以当前架构采取：

1. **先保证主链路可跑通**
2. 再把高级功能做成可选增强

## 5. 当前实现与 V3 文档的差异

| 项目 | V3 文档 | 当前实现 |
| --- | --- | --- |
| 脚本形式 | `.sh` | 适配为 `PowerShell .ps1` |
| 向量搜索 | 假定外部模型 | 默认纯 Python 轻量索引 |
| tree-sitter | 真实 AST | 当前为轻量结构扫描，占位可升级 |
| Docker | 视为强依赖 | 当前为可选增强 |
| Git 自动化 | 全自动默认 | 当前为脚本化辅助，显式执行 |

## 6. 日常工作流

1. `start_agent.ps1` 检查环境
2. `ai_task.ps1` 生成任务提示并自动拼装上下文
3. 选择手动 `codex` 或 `codex exec`
4. `run_tests.ps1` 在本机环境验证结果
5. `auto_test_loop.ps1` 在失败时尝试自动修复
6. `auto_commit.ps1` / `auto_pr.ps1` 作为收尾动作

## 7. 后续升级建议

如果你的业务项目已经稳定使用这套骨架，再考虑升级：

1. 把 `vector_index.py` 替换成真实 embedding / 向量库
2. 把 `tree_parser.js` 替换成真正的 tree-sitter 接口
3. 用 GitHub Actions 接管 CI/CD 层
