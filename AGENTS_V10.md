# Codex AI Coding Agent Guide v10 - Enhanced Edition

*(AI Coding Agent V3 Enhanced Edition - 升级版)*

---

## 🚀 v10.0 新特性概览

本次更新大幅增强了 AI Coding Agent 的能力，新增了 8 大功能模块：

1. 🔌 **MCP 服务器扩展** - Git, Filesystem, Playwright, GitHub 等
2. 🧪 **测试增强** - 覆盖率统计、多类型测试
3. 🧠 **记忆系统升级** - ChromaDB 向量存储、语义搜索
4. 🎯 **上下文构建优化** - 智能选择、重要性评分
5. 📊 **性能监控** - 执行时间、CPU/内存监控
6. 🛡️ **错误处理增强** - 智能恢复建议
7. 🎨 **工作流可视化** - ASCII 流程图、Mermaid 图表
8. 🔄 **CI/CD 集成** - GitHub Actions 工作流

详细使用说明请参考 `ENHANCED_GUIDE.md`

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

# 2. AI Coding Architecture (Enhanced)

当前系统使用 **AI Coding Agent V3 Enhanced 架构**：

```
User Task
  ↓
Task Planner (tools/task_planner.py)
  ↓
Enhanced Context Builder (tools/enhanced_context_builder.py) ⭐ NEW
  ↓
  ├─→ Enhanced Memory Store (ChromaDB) ⭐ NEW
  ├─→ Git History (tools/git_analyzer.py)
  └─→ Code Vector Index (tools/vector_index.py)
  ↓
Codex CLI
  ↓
  ├─→ Serena MCP (语义定位)
  ├─→ Git MCP (Git 操作) ⭐ NEW
  ├─→ Filesystem MCP (文件操作) ⭐ NEW
  ├─→ Playwright MCP (E2E 测试) ⭐ NEW
  └─→ GitHub MCP (GitHub 集成) ⭐ NEW
  ↓
Code Modification
  ↓
Enhanced Test Runner (scripts/run_tests_enhanced.ps1) ⭐ NEW
  ↓
Error Handler (tools/error_handler.py) ⭐ NEW
  ↓
Auto Commit (scripts/auto_commit.ps1)
  ↓
Auto PR (scripts/auto_pr.ps1)
  ↓
Performance Monitor (tools/performance_monitor.py) ⭐ NEW
  ↓
Enhanced Memory Update ⭐ NEW
```

---

# 3. Tool Stack (Enhanced)

### 核心工具

| 工具                    | 用途           | 版本     | 文件路径                             |
| --------------------- | ------------ | ------ | ------------------------------ |
| Serena                | 代码语义分析       | 核心     | MCP 服务器                         |
| Enhanced Memory Store | 项目长期记忆       | ⭐ NEW | tools/enhanced_memory_store.py   |
| Enhanced Context Builder | 智能上下文构建  | ⭐ NEW | tools/enhanced_context_builder.py |

### MCP 服务器

| 服务器           | 用途           | 状态    |
| ------------- | ------------ | ----- |
| Serena        | 语义分析         | ✅ 启用 |
| Git MCP       | Git 操作       | ⭐ NEW |
| Filesystem    | 文件操作         | ⭐ NEW |
| Playwright    | E2E 测试        | ⭐ NEW |
| GitHub        | GitHub 集成    | ⭐ NEW |
| SQLite        | 本地数据库       | ⭐ NEW |
| Postgres      | 远程数据库       | ⭐ NEW |

### 增强工具

| 工具                | 用途       | 文件路径                       |
| ----------------- | -------- | -------------------------- |
| Performance Monitor | 性能监控     | tools/performance_monitor.py |
| Error Handler      | 错误处理和恢复  | tools/error_handler.py       |
| Workflow Visualizer | 工作流可视化   | tools/workflow_visualizer.py |
| Enhanced Test Runner | 增强测试执行器 | scripts/run_tests_enhanced.ps1 |

---

# 4. Quick Setup

### 快速开始（3 步）

```powershell
# 步骤 1: 安装增强依赖
.\scripts\install_enhanced_deps.ps1

# 步骤 2: 配置 MCP 服务器
Copy-Item .codex\config.toml.enhanced .codex\config.toml

# 步骤 3: 运行测试
.\scripts\run_tests_enhanced.ps1 -Coverage
```

---

# 5. Testing Strategy (Enhanced)

### 测试类型

| 测试类型       | 目录                 | 命令                                    |
| ---------- | ------------------ | ------------------------------------- |
| 单元测试       | tests/unit/        | `.\scripts\run_tests_enhanced.ps1`        |
| 集成测试       | tests/integration/ | `.\scripts\run_tests_enhanced.ps1 -Integration` |
| 性能测试       | tests/performance/ | `.\scripts\run_tests_enhanced.ps1 -Performance` |

### 测试覆盖率

- **目标**: 80% 以上
- **命令**: `.\scripts\run_tests_enhanced.ps1 -Coverage`
- **报告**: `test-reports/coverage_XXXXXX/index.html`

---

# 6. Memory Management (Enhanced)

### 向量存储

```python
from tools.enhanced_memory_store import get_memory_store

store = get_memory_store()

# 添加记忆
store.add_entry(
    memory="bugs",
    title="登录接口超时",
    body="网络延迟超过3秒时登录会超时",
    tags=["bug", "login"]
)

# 语义搜索
results = store.semantic_search("登录 超时", top_k=5)

# 统计信息
stats = store.get_statistics()
```

详细说明：`docs/ENHANCED_MEMORY_GUIDE.md`

---

# 7. Performance Monitoring (NEW)

```python
from tools.performance_monitor import get_monitor

monitor = get_monitor()

with monitor.measure("task_execution"):
    # 执行任务
    pass

# 生成报告
report_path = monitor.generate_report()
```

---

# 8. Error Handling (NEW)

```python
from tools.error_handler import handle_errors

@handle_errors({"operation": "test"})
def risky_operation():
    # 可能出错的操作
    pass
```

---

# 9. Workflow Visualization (NEW)

```python
from tools.workflow_visualizer import WorkflowVisualizer

viz = WorkflowVisualizer()
viz.add_step("analyze", "Analyze Task", "Understand requirements")
print(viz.generate_ascii_flowchart())
```

---

# 10. CI/CD Pipeline (NEW)

### 工作流文件

`.github/workflows/ci-cd.yml`

### 触发条件

- Push to main/develop
- Pull Request to main/develop

---

# 11. 重要文件索引

| 文件                          | 用途           |
| --------------------------- | ------------ |
| ENHANCED_GUIDE.md           | 完整使用指南 ⭐    |
| .codex/MCP_GUIDE.md         | MCP 配置指南 ⭐    |
| docs/TESTING_GUIDE.md       | 测试指南 ⭐       |
| docs/ENHANCED_MEMORY_GUIDE.md | 记忆系统指南 ⭐     |
| .codex/config.toml.enhanced | 增强配置文件 ⭐     |
| requirements-enhanced.txt   | 增强依赖 ⭐       |

---

# 12. Version History

### v10.0 - Enhanced Edition (2026-03-18)
- ✅ 新增 MCP 服务器（Git, Filesystem, Playwright, GitHub）
- ✅ 增强测试系统（覆盖率、多类型测试）
- ✅ 集成 ChromaDB 向量存储
- ✅ 智能上下文构建器
- ✅ 性能监控系统
- ✅ 增强错误处理
- ✅ 工作流可视化
- ✅ CI/CD 管道

### v9.0 - V3 Stable (Previous)
- V3 架构
- 核心工具栈
- 基础记忆系统

---

## 📚 完整文档

- **完整使用指南**: `ENHANCED_GUIDE.md`
- **MCP 配置指南**: `.codex/MCP_GUIDE.md`
- **测试指南**: `docs/TESTING_GUIDE.md`
- **记忆系统指南**: `docs/ENHANCED_MEMORY_GUIDE.md`

---

**Enhanced AI Coding Agent v10.0 - 让编程更智能！** 🚀
