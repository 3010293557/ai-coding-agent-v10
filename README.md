# ai-coding-agent

这是一个基于 `Codex CLI + Serena + AGENTS.md + tests` 的 **Windows 优先 AI Coding Agent 模板仓库**。

它不是一个“自动替你完成一切”的黑盒平台，而是一套 **可落地、可维护、可逐步升级** 的工程骨架：

- 核心必需：`Codex CLI`、`Serena`、`ripgrep`、`AGENTS.md`、统一测试入口
- 当前已实现：任务拆解、任务上下文构建、轻量语义索引、memory、自动测试循环、自动提交、自动 PR
- 可选增强：真实 tree-sitter、外部向量模型、GitHub Actions

## 为什么这样设计

结合 `V3工程设计文档.md`、现有 `AGENTS.md` 和历史分析，这个仓库采用了一个更实用的平衡方案：

1. 保留 V3 的流程化思想
2. 保留 `AGENTS.md` 的行为约束
3. 避免把系统做成过度工程的“大而全平台”
4. 所有高级能力都允许“可选启用、缺失降级”

一句话总结：

> 先把 AI coding 跑稳，再逐步升级自动化深度。

## 目录结构

```text
ai-coding-agent/
├── .codex/
├── AGENTS.md
├── ARCHITECTURE.md
├── INSTALL.md
├── PROJECT_CONTEXT.md
├── README.md
├── USAGE.md
├── docker/
├── docs/
├── memory/
├── scripts/
├── tests/
└── tools/
```

当前增强版新增的关键文件：

- `tools/context_builder.py`
- `scripts/rebuild_index.ps1`
- `scripts/search_memory.ps1`

## 快速开始

### 1. 安装 Codex CLI

```powershell
npm install -g @openai/codex
codex login
```

### 2. 准备 Serena 配置

```powershell
Copy-Item .codex\config.toml.example .codex\config.toml
```

### 3. 初始化仓库

```powershell
git init
```

### 4. 运行环境检查

```powershell
powershell -ExecutionPolicy Bypass -File .\scripts\start_agent.ps1
```

### 5. 运行测试

```powershell
powershell -ExecutionPolicy Bypass -File .\scripts\run_tests.ps1
```

### 6. 创建任务

```powershell
powershell -ExecutionPolicy Bypass -File .\scripts\ai_task.ps1 -Task "分析 user service 并增加 JWT 校验"
```

如果你要启用增强链路：

```powershell
powershell -ExecutionPolicy Bypass -File .\scripts\ai_task.ps1 -Task "分析 user service 并增加 JWT 校验" -Execute -BuildIndexIfMissing -AutoCommit
```

## 推荐阅读顺序

1. `INSTALL.md`
2. `USAGE.md`
3. `ARCHITECTURE.md`
4. `PROJECT_CONTEXT.md`
5. `docs/DEVELOPMENT.md`

## 当前实现边界

- 已实现的是 **工程骨架与辅助脚本**，不是完整的自主演化平台
- `scripts/ai_task.ps1` 和 `scripts/auto_test_loop.ps1` 依赖你已安装并登录 `Codex CLI`
- `tree_parser.js` 当前是轻量结构扫描器，不是完整 tree-sitter AST
- 当前仓库统一采用本机 PowerShell 工作流

## 相关文档

- 安装部署：`INSTALL.md`
- 使用手册：`USAGE.md`
- 架构说明：`ARCHITECTURE.md`
- 开发约定：`docs/DEVELOPMENT.md`
- 排障指南：`docs/DEBUGGING.md`
