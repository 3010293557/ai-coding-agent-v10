# 🚀 AI Coding Agent 增强版 - 完整使用指南

## 📋 概述

本项目是 **ai-coding-agent** 的增强版，在原有基础上新增了大量功能，使其成为一个**企业级的 AI 编程助手**。

---

## ✨ 新增功能清单

### 1. 🔌 MCP 服务器扩展
- ✅ Git MCP - Git 仓库操作
- ✅ Filesystem MCP - 增强文件操作
- ✅ Playwright MCP - 端到端测试
- ✅ GitHub MCP - GitHub 集成
- ✅ SQLite/Postgres MCP - 数据库操作

### 2. 🧪 测试增强
- ✅ 测试覆盖率统计
- ✅ 多种测试类型（单元、集成、性能）
- ✅ HTML/XML 报告生成
- ✅ 性能监控

### 3. 🧠 记忆系统升级
- ✅ ChromaDB 向量存储
- ✅ 语义搜索能力
- ✅ 自动知识捕获
- ✅ 备份与恢复

### 4. 🎯 上下文构建优化
- ✅ 智能上下文选择
- ✅ 重要性评分
- ✅ 上下文压缩
- ✅ 多源信息整合

### 5. 📊 性能监控
- ✅ 执行时间追踪
- ✅ CPU/内存监控
- ✅ 性能报告生成

### 6. 🛡️ 错误处理增强
- ✅ 智能错误恢复建议
- ✅ 错误记录和分析
- ✅ 自动重试机制

### 7. 🎨 工作流可视化
- ✅ ASCII 流程图
- ✅ Mermaid 图表
- ✅ 步骤状态追踪

### 8. 🔄 CI/CD 集成
- ✅ GitHub Actions 工作流
- ✅ 自动化测试
- ✅ 代码质量检查
- ✅ 安全扫描

---

## 🚀 快速开始

### 步骤 1: 安装增强依赖

```powershell
# 安装所有增强依赖
.\scripts\install_enhanced_deps.ps1

# 或选择安装
.\scripts\install_enhanced_deps.ps1 -SkipTesting  # 跳过测试工具
.\scripts\install_enhanced_deps.ps1 -SkipVector   # 跳过向量数据库
```

### 步骤 2: 配置 MCP 服务器

```powershell
# 备份原配置
Copy-Item .codex\config.toml .codex\config.toml.backup

# 使用增强配置
Copy-Item .codex\config.toml.enhanced .codex\config.toml

# 重启 Codex
codex restart
```

### 步骤 3: 运行测试

```powershell
# 基础测试
.\scripts\run_tests_enhanced.ps1

# 带覆盖率的测试
.\scripts\run_tests_enhanced.ps1 -Coverage

# 集成测试
.\scripts\run_tests_enhanced.ps1 -Integration -Coverage
```

### 步骤 4: 使用增强功能

```python
# 使用增强记忆系统
from tools.enhanced_memory_store import get_memory_store

store = get_memory_store()
store.add_entry(
    memory="bugs",
    title="登录接口超时",
    body="网络延迟超过3秒时登录会超时",
    tags=["bug", "login"]
)

# 语义搜索
results = store.semantic_search("登录 超时", top_k=5)

# 使用智能上下文构建
from tools.enhanced_context_builder import build_smart_context

context = build_smart_context("优化数据库查询性能")

# 使用性能监控
from tools.performance_monitor import get_monitor

monitor = get_monitor()
with monitor.measure("task_execution"):
    # 执行任务
    pass

# 生成性能报告
report_path = monitor.generate_report()

# 使用错误处理
from tools.error_handler import handle_errors

@handle_errors({"operation": "test"})
def risky_operation():
    # 可能出错的操作
    pass
```

---

## 📁 项目结构

```
ai-coding-agent/
├── .codex/
│   ├── config.toml                 # 原始配置
│   ├── config.toml.enhanced       # 增强配置 ⭐
│   └── MCP_GUIDE.md               # MCP 使用指南 ⭐
├── .github/
│   └── workflows/
│       └── ci-cd.yml              # CI/CD 配置 ⭐
├── docs/
│   ├── TESTING_GUIDE.md           # 测试指南 ⭐
│   └── ENHANCED_MEMORY_GUIDE.md   # 记忆系统指南 ⭐
├── scripts/
│   ├── install_enhanced_deps.ps1  # 依赖安装脚本 ⭐
│   ├── run_tests_enhanced.ps1     # 增强测试脚本 ⭐
│   └── ...                        # 其他脚本
├── tools/
│   ├── enhanced_memory_store.py   # 增强记忆系统 ⭐
│   ├── enhanced_context_builder.py # 智能上下文构建 ⭐
│   ├── performance_monitor.py     # 性能监控 ⭐
│   ├── error_handler.py           # 错误处理 ⭐
│   ├── workflow_visualizer.py     # 工作流可视化 ⭐
│   └── ...                        # 其他工具
├── tests/
│   ├── unit/                      # 单元测试 ⭐
│   ├── integration/               # 集成测试 ⭐
│   └── performance/               # 性能测试 ⭐
├── memory/
│   ├── vector_db/                 # 向量数据库 ⭐
│   └── backups/                   # 备份目录 ⭐
└── requirements-enhanced.txt      # 增强依赖 ⭐
```

---

## 📖 详细文档

### MCP 服务器配置
📄 `.codex/MCP_GUIDE.md` - 完整的 MCP 配置和使用指南

### 测试增强
📄 `docs/TESTING_GUIDE.md` - 测试框架使用指南

### 记忆系统
📄 `docs/ENHANCED_MEMORY_GUIDE.md` - 增强记忆系统使用指南

---

## 🎯 使用场景

### 场景 1: 智能代码修复

```powershell
# 1. 创建任务
.\scripts\ai_task.ps1 -Task "修复登录接口的超时问题" -BuildIndexIfMissing

# 2. 系统自动：
#    - 从记忆中搜索相关 Bug
#    - 分析 Git 历史中的类似修复
#    - 使用语义定位找到相关代码
#    - 执行修复
#    - 运行测试验证
#    - 记录修复过程到 Memory
```

### 场景 2: 性能优化

```powershell
# 1. 运行性能测试
.\scripts\run_tests_enhanced.ps1 -Performance

# 2. 分析性能报告
#    - 识别瓶颈
#    - 查看历史优化经验
#    - 执行优化
#    - 对比前后性能
```

### 场景 3: 团队协作

```powershell
# 1. 设置共享向量数据库
# 2. 团队成员共享 Memory
# 3. 自动同步最佳实践
# 4. 统一的错误处理策略
```

---

## 🛠️ 故障排查

### 问题 1: ChromaDB 安装失败

```bash
pip install chromadb --no-cache-dir
pip install sentence-transformers
```

### 问题 2: MCP 服务器无法启动

```powershell
# 检查 uvx 是否安装
uvx --version

# 手动测试 MCP
uvx --from git+https://github.com/oraios/serena serena start-mcp-server --context codex
```

### 问题 3: 测试覆盖率低

```powershell
# 运行详细的覆盖率报告
.\scripts\run_tests_enhanced.ps1 -Coverage -MinCoverage 80

# 查看未覆盖的代码
# 打开 test-reports/coverage_XXXXXX/index.html
```

---

## 📊 性能指标

### 基准性能
- 任务规划: < 100ms
- 上下文构建: < 500ms
- 语义搜索: < 200ms
- 测试执行: < 30s

### 资源占用
- 内存: ~500MB (含向量数据库)
- 磁盘: ~100MB (含索引和 Memory)
- CPU: < 10% (空闲时)

---

## 🎓 最佳实践

### 1. Memory 管理
- 定期备份 Memory
- 清理过期记录
- 统一标签规范

### 2. 测试策略
- 保持 80% 以上覆盖率
- 单元测试快速
- 集成测试全面
- 性能测试独立

### 3. 代码质量
- 定期运行 lint
- 使用 type hints
- 编写文档字符串

### 4. CI/CD
- 每次提交都测试
- 代码审查通过后合并
- 定期发布新版本

---

## 🔮 未来规划

### 短期（1-2个月）
- [ ] 支持更多 MCP 服务器
- [ ] 增强可视化报告
- [ ] 优化性能监控

### 中期（3-6个月）
- [ ] Web UI 界面
- [ ] 多语言支持
- [ ] 插件系统

### 长期（6-12个月）
- [ ] 分布式架构
- [ ] 实时协作
- [ ] AI 自进化

---

## 🤝 贡献指南

1. Fork 项目
2. 创建功能分支
3. 编写测试
4. 确保 CI/CD 通过
5. 提交 Pull Request

---

## 📄 许可证

MIT License

---

## 🙏 致谢

- OpenAI Codex CLI
- Serena 语义分析
- ChromaDB 向量数据库
- 所有贡献者

---

## 📞 联系方式

- 问题反馈: GitHub Issues
- 功能建议: GitHub Discussions
- 文档: 项目 Wiki

---

**开始使用增强版 AI Coding Agent，让编程更智能！** 🚀
