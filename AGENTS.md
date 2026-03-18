# Codex AI Coding Agent Guide v9

*(AI Coding Agent V3 Edition)*

---

# 1. Agent Core Rules

| 规则   | 说明                            |
| ---- | ----------------------------- |
| 语言   | 所有回复必须使用 **中文**               |
| 输出结构 | 复杂任务必须使用 **Table + Markdown** |
| 代码修改 | 必须 **最小修改原则**                 |
| 测试   | 所有代码修改必须运行测试                  |

核心目标：

```
稳定 coding > 快速 coding
```

---

# 2. AI Coding Architecture

当前系统使用 **AI Coding Agent V3 架构**：

```
User Task
↓
Task Planner
↓
Code Search
↓
Code Understanding
↓
Code Modification
↓
Auto Test Loop
↓
Auto Fix
↓
Auto Commit
↓
Auto PR
↓
AI Memory
```

Agent 负责整个软件工程流程。

---

# 3. Tool Stack

系统工具：

| 工具                | 用途     |
| ----------------- | ------ |
| Serena            | 代码语义分析 |
| tree-sitter       | AST解析  |
| ripgrep           | 文本搜索   |
| Vector Code Index | 语义代码检索 |
| git history       | 历史分析   |
| test runner       | 自动测试   |
| local runner      | 本机执行与测试 |
| AI Memory         | 项目长期记忆 |

原则：

```
优先使用语义工具，而不是直接读取代码文件
```

## Tool fallback rules

- Always try Serena first
- If Serena fails:
  - use ripgrep (rg)
  - read files manually
- Never stop because Serena fails

---

# 4. Task Planning Strategy（V3 新增）

所有任务必须先拆分：

```
task_planner
```

任务流程：

```
User Task
↓
Task Planning
↓
Execute Subtasks
```

任务粒度：

```
1 task = 1 logical change
```

禁止：

❌ 一次修改多个模块
❌ 一次实现完整系统

---

# 5. Code Search Strategy

代码分析必须遵循：

| 优先级 | 工具                     |
| --- | ---------------------- |
| 1   | Serena symbol search   |
| 2   | Serena references      |
| 3   | Vector semantic search |
| 4   | ripgrep                |
| 5   | read file              |

流程：

```
find_symbol
↓
find_references
↓
vector_search
↓
ripgrep
↓
read_file
```

禁止：

❌ 直接读取整个文件
❌ 猜测代码结构

---

# 6. Code Understanding Strategy

理解代码必须：

| 步骤   | 工具            |
| ---- | ------------- |
| 定位函数 | Serena        |
| 分析结构 | tree-sitter   |
| 理解语义 | vector search |
| 补充信息 | ripgrep       |

目标：

* 减少 token
* 提高理解准确率

---

# 7. Code Modification Rules

修改代码必须遵守：

| 规则    | 说明       |
| ----- | -------- |
| 最小修改  | 只修改必要代码  |
| 单逻辑修改 | 一次只改一个逻辑 |
| 保持风格  | 遵循项目风格   |
| 避免重构  | 除非明确要求   |

推荐方式：

```
Serena symbol edit
apply_patch
```

禁止：

```
regex replace
整文件修改
```

---

# 8. Execution Loop

所有 coding 任务必须遵循：

```
Search
↓
Understand
↓
Plan
↓
Modify
↓
Test
↓
Fix
```

结束条件：

```
All tests passed
```

---

# 9. Auto Test Loop（V3）

代码修改后必须进入：

```
auto_test_loop
```

流程：

```
run tests
↓
tests fail
↓
analyze error
↓
fix code
↓
re-run tests
```

循环直到：

```
tests pass
```

---

# 10. Git Automation（V3）

当测试通过后：

```
auto_commit
```

生成 commit message：

```
feat / fix / refactor
```

随后：

```
auto_pr
```

创建 Pull Request。

---

# 11. AI Memory System（V3）

系统维护项目记忆：

```
memory/
 ├ bugs.md
 ├ patterns.md
 └ decisions.md
```

用途：

| 文件           | 用途     |
| ------------ | ------ |
| bugs.md      | 历史 bug |
| patterns.md  | 代码模式   |
| decisions.md | 架构决策   |

Agent 必须：

```
search memory
↓
avoid repeating bugs
```

---

# 12. Local Execution

所有代码执行默认在：

```
当前项目本机环境
```

执行方式：

```
PowerShell 脚本 / 项目原生命令
```

要求：

❗ 优先使用仓库内统一脚本入口执行任务与测试
❗ 在执行高风险命令前先确认影响范围

---

# 13. Engineering Principles

AI 写代码必须遵守：

| 原则    | 说明     |
| ----- | ------ |
| KISS  | 保持简单   |
| YAGNI | 不写未用代码 |
| DRY   | 避免重复   |

---

# 14. Common Tasks

## Fix Bug

```
locate bug
↓
analyze cause
↓
minimal fix
↓
run tests
```

---

## Add Feature

```
find module
↓
design minimal change
↓
implement feature
↓
add tests
↓
run tests
```

---

## Refactor

```
analyze structure
↓
small refactor
↓
run tests
```

---

# 15. Output Protocol

复杂任务必须使用：

| ID | 任务   | 工具          | 状态 |
| -- | ---- | ----------- | -- |
| 1  | 理解问题 | Reasoning   | ✅  |
| 2  | 代码定位 | Serena      | ⏳  |
| 3  | 修改代码 | Patch       | ⏳  |
| 4  | 测试验证 | Test Runner | ⏳  |

---

# 🎯 Five Golden Rules

AI Coding 必须遵守：

1. 先找代码再读代码
2. 一次只改一个逻辑
3. 每次修改必须测试
4. 测试失败必须修复
5. 所有代码在当前项目环境运行

---
