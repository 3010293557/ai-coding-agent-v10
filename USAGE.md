# Usage Guide

## 1. 日常使用目标

这套模板最推荐的使用方式不是“一键全自动”，而是：

```text
你给清晰任务
→ Codex 结合 AGENTS.md 执行
→ Serena / ripgrep 定位代码
→ 修改后强制跑测试
→ 成功后再决定是否提交 / PR
```

这也是当前实现最稳定、最容易长期维护的方式。

## 2. 启动前准备

每次开始工作前，建议先执行：

```powershell
powershell -ExecutionPolicy Bypass -File .\scripts\start_agent.ps1
```

它会检查：

- `python`
- `git`
- `npm`
- `uvx`
- `codex`
- `rg`
- `docker`（可选）

## 3. 标准工作流

### 步骤 1：明确任务范围

你给 Codex 的任务，最好遵守这三个原则：

1. 只改一个逻辑
2. 指明目标模块
3. 指明不要改什么

推荐写法：

```text
先分析 user service。

然后在 login API 中增加 JWT 校验。

不要修改其他模块。
```

不推荐写法：

```text
帮我优化整个系统。
```

### 步骤 2：生成任务文件

```powershell
powershell -ExecutionPolicy Bypass -File .\scripts\ai_task.ps1 -Task "先分析 user service，再给 login API 增加 JWT 校验，不要修改其他模块"
```

这个命令会：

- 调用 `tools/task_planner.py`
- 调用 `tools/context_builder.py`
- 生成 `.codex/tasks/<timestamp>-task.md`
- 把任务要求、约束、拆解步骤、memory / vector / git 上下文写入任务文件

### 步骤 3：选择执行模式

#### 模式 A：手动模式（最稳）

先生成任务文件，再自己进入 `codex`：

```powershell
codex
```

然后把任务文件内容粘进去执行。

#### 模式 B：脚本触发 `codex exec`

```powershell
powershell -ExecutionPolicy Bypass -File .\scripts\ai_task.ps1 -Task "修复登录接口测试失败" -Execute
```

如果你已经确认仓库和权限设置没问题，也可以启用更激进的模式：

```powershell
powershell -ExecutionPolicy Bypass -File .\scripts\ai_task.ps1 -Task "修复登录接口测试失败" -Execute -FullAuto
```

如果你要走增强链路：

```powershell
powershell -ExecutionPolicy Bypass -File .\scripts\ai_task.ps1 -Task "修复登录接口测试失败" -Execute -BuildIndexIfMissing -AutoCommit
```

## 4. 测试与自动修复

### 4.1 手动跑测试

```powershell
powershell -ExecutionPolicy Bypass -File .\scripts\run_tests.ps1
```

### 4.2 自动测试循环

```powershell
powershell -ExecutionPolicy Bypass -File .\scripts\auto_test_loop.ps1 -Task "修复登录接口测试失败"
```

这个脚本会：

1. 跑测试
2. 如果失败，记录日志到 `.ai/logs/`
3. 调用 `codex exec` 把错误回推给 Codex
4. 再次跑测试
5. 循环直到成功或达到最大次数

## 5. 轻量语义索引的用法

### 5.1 构建索引

```powershell
python .\tools\vector_index.py --source . --output .ai\index.json
```

或使用脚本包装：

```powershell
powershell -ExecutionPolicy Bypass -File .\scripts\rebuild_index.ps1
```

### 5.2 搜索索引

```powershell
python .\tools\vector_search.py "jwt login auth"
```

适合的场景：

- Serena 还没完全激活
- 你想在大仓库里做一层补充检索
- 你需要快速找“可能相关”的代码块

不适合的场景：

- 需要真实 AST 级别分析
- 需要跨语言精确语义跳转

## 6. Memory 系统的用法

### 6.1 记录 bug

```powershell
python .\tools\memory_store.py add bugs "修复缓存 Key 冲突" "原因是 user_id 与 tenant_id 没有同时进入 key。"
```

### 6.2 查看某类记忆

```powershell
python .\tools\memory_store.py list bugs
```

### 6.3 搜索记忆

```powershell
python .\tools\memory_store.py search bugs tenant
```

或使用脚本包装：

```powershell
powershell -ExecutionPolicy Bypass -File .\scripts\search_memory.ps1 -MemoryName bugs -Keyword tenant
```

## 7. Git 自动化的用法

### 7.1 生成提交建议

```powershell
powershell -ExecutionPolicy Bypass -File .\scripts\auto_commit.ps1
```

### 7.2 真正执行提交

```powershell
powershell -ExecutionPolicy Bypass -File .\scripts\auto_commit.ps1 -Execute
```

### 7.3 创建 PR

```powershell
powershell -ExecutionPolicy Bypass -File .\scripts\auto_pr.ps1 -Base main
```

前提：

- 当前目录已经 `git init`
- 已配置远端仓库
- 已安装并登录 `gh`

## 8. 推荐的日常节奏

### 最稳版本

```text
start_agent.ps1
→ ai_task.ps1 生成任务
→ 手动进入 codex
→ run_tests.ps1
→ auto_commit.ps1（可选）
```

### V3 增强版

```text
start_agent.ps1
→ ai_task.ps1 -Execute
→ auto_test_loop.ps1
→ auto_commit.ps1 -Execute
→ auto_pr.ps1
```

### 增强版

```text
start_agent.ps1
→ ai_task.ps1 -Execute -BuildIndexIfMissing
→ auto_test_loop.ps1
→ auto_commit.ps1 -Execute
→ auto_pr.ps1
```

## 9. 迁移到业务项目时怎么改

如果你把这套模板迁移到真实项目，优先修改这些地方：

1. `PROJECT_CONTEXT.md`
2. `scripts/run_tests.ps1`
3. `scripts/ai_task.ps1`
4. `.codex/config.toml`

其中最重要的是测试命令，因为这是闭环的核心。

## 10. 使用边界

这套模板能很好处理：

- CRUD / API 改动
- 中小型功能开发
- 定向 bug 修复
- 自动测试与回归验证

它不应该被当成：

- 完全自动的软件工程平台
- 无需人审查的大规模重构系统
- 一次就能覆盖所有企业级场景的万能方案

## 11. 一条最重要的建议

如果你只记住一件事，请记住：

> `AGENTS.md + 清晰任务描述 + 强制测试`，比堆更多工具更重要。
