# Debugging Guide

## 1. `codex` 命令不存在

### 现象

```text
The term 'codex' is not recognized...
```

### 处理

```powershell
npm install -g @openai/codex
codex --version
codex login
```

## 2. Serena 没有生效

### 现象

- Codex 没有看到 Serena MCP
- 语义搜索没有出现

### 处理

1. 确认 `.codex/config.toml` 存在
2. 确认 `uvx` 可用
3. 检查 Serena 启动命令是否和当前版本一致
4. 在真实代码仓库里重新执行 Serena 初始化

## 3. PowerShell 无法执行脚本

### 现象

```text
running scripts is disabled on this system
```

### 处理

```powershell
Set-ExecutionPolicy -Scope CurrentUser RemoteSigned
```

或使用：

```powershell
powershell -ExecutionPolicy Bypass -File .\scripts\start_agent.ps1
```

## 4. `auto_test_loop.ps1` 运行后没有自动修复

### 常见原因

1. `codex` 未登录
2. 当前目录不是 git 仓库
3. 任务提示太宽泛
4. 测试错误日志不够聚焦

### 建议

- 先手动跑一次 `scripts/run_tests.ps1`
- 把最关键的失败日志收敛到单一问题
- 再交给 `codex exec`

## 5. `vector_search.py` 搜不到结果

### 排查顺序

1. 先确认已经执行过 `vector_index.py`
2. 检查索引目录是否正确
3. 检查查询词是否过于抽象
4. 优先用模块名、函数名、关键术语搜索

## 6. `auto_commit.ps1` 无法提交

### 排查

1. 是否已经 `git init`
2. 是否真的有改动文件
3. 用户名/邮箱是否已配置

### 配置示例

```powershell
git config user.name "Your Name"
git config user.email "you@example.com"
```

## 7. `auto_pr.ps1` 无法创建 PR

### 排查

1. 是否安装了 `gh`
2. 是否执行了 `gh auth login`
3. 是否配置了 `origin`
4. 当前分支是否已成功推送

## 8. 中文输出乱码怎么办

### 现象

- `task.md` 里的中文表格乱码
- `memory` 或上下文输出出现乱码

### 当前模板已做的处理

- `scripts/ai_task.ps1`
- `scripts/run_tests.ps1`
- `scripts/rebuild_index.ps1`
- `scripts/search_memory.ps1`

都已设置：

```text
PYTHONUTF8=1
PYTHONIOENCODING=utf-8
```

如果你迁移脚本到别的项目，也要保留这两项设置。

## 9. 最容易忽略的问题

最常见的问题不是工具，而是任务描述：

- 任务太大
- 改动范围不明确
- 没有告诉 AI 不要动什么
- 没有把测试作为明确约束

所以排障时，一定先反查你的任务提示词是否足够具体。
