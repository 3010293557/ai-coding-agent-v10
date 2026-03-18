# MCP 服务器配置说明

## 📋 可用的 MCP 服务器

### 1. Serena（核心）
- **用途**: 语义代码分析和定位
- **状态**: ✅ 启用
- **必需**: 是

### 2. Git MCP
- **用途**: Git 仓库操作、历史分析、分支管理
- **状态**: ✅ 启用
- **必需**: 是
- **功能**:
  - 自动分析 Git 历史
  - 智能分支切换
  - 自动提交和回滚

### 3. Filesystem MCP
- **用途**: 增强文件操作、批量处理
- **状态**: ✅ 启用
- **必需**: 是
- **功能**:
  - 智能文件搜索
  - 批量重命名
  - 目录结构分析

### 4. Playwright MCP（可选）
- **用途**: 端到端测试、浏览器自动化
- **状态**: ⚪ 可选
- **必需**: 否
- **功能**:
  - 自动 UI 测试
  - 浏览器操作
  - 截图和录制

### 5. GitHub MCP（可选）
- **用途**: GitHub 集成、PR 管理
- **状态**: ⚪ 可选
- **必需**: 否
- **前置要求**: 需要设置 `GITHUB_TOKEN` 环境变量
- **功能**:
  - 自动创建 PR
  - 代码审查
  - Issue 管理

### 6. SQLite MCP
- **用途**: 本地数据库操作
- **状态**: ✅ 启用
- **必需**: 否
- **功能**:
  - SQL 查询
  - 数据导入导出
  - 数据库迁移

### 7. Postgres MCP（可选）
- **用途**: 远程数据库操作
- **状态**: ⚪ 可选
- **必需**: 否
- **前置要求**: 需要设置 `POSTGRES_URL` 环境变量
- **功能**:
  - 远程数据库连接
  - 高级查询
  - 性能优化

---

## 🚀 使用指南

### 启用增强配置

```powershell
# 1. 备份原配置
Copy-Item .codex\config.toml .codex\config.toml.backup

# 2. 使用增强配置
Copy-Item .codex\config.toml.enhanced .codex\config.toml

# 3. 重启 Codex
codex restart
```

### 配置环境变量（可选 MCP）

```powershell
# 设置 GitHub Token（用于 GitHub MCP）
$env:GITHUB_TOKEN = "your_github_token_here"

# 设置 PostgreSQL URL（用于 Postgres MCP）
$env:POSTGRES_URL = "postgresql://user:password@localhost:5432/dbname"
```

---

## 🎯 Profile 使用指南

### Exploration Profile（探索模式）
```powershell
codex --profile exploration
```
- 无需确认，快速迭代
- 适合实验性任务

### Production Profile（生产模式）
```powershell
codex --profile production
```
- 严格审批，高安全
- 需要通过测试才能提交

### Debug Profile（调试模式）
```powershell
codex --profile debug
```
- 详细日志
- 超时时间无限

### Default Profile（默认模式）
```powershell
codex
```
- 平衡效率与安全
- 适合日常开发

---

## 📊 监控和日志

### 查看使用日志
```powershell
# 查看最新日志
Get-Content .codex\usage.log -Tail 50

# 搜索错误
Select-String -Path .codex\usage.log -Pattern "ERROR"

# 统计使用情况
Get-Content .codex\usage.log | Measure-Object -Line
```

---

## 🔧 故障排查

### 问题：MCP 服务器启动失败
```powershell
# 检查 uvx 是否安装
uvx --version

# 手动测试 MCP 服务器
uvx --from git+https://github.com/oraios/serena serena start-mcp-server --context codex
```

### 问题：GitHub MCP 无权限
```powershell
# 检查 Token 是否设置
echo $env:GITHUB_TOKEN

# 测试 Token
curl -H "Authorization: token $env:GITHUB_TOKEN" https://api.github.com/user
```

### 问题：数据库连接失败
```powershell
# 测试 SQLite
python -c "import sqlite3; print(sqlite3.sqlite_version)"

# 测试 PostgreSQL
python -c "import psycopg2; print('PostgreSQL client installed')"
```

---

## 🎨 自定义配置

### 添加自定义 MCP
```toml
[mcp_servers.my_custom]
command = "uvx"
args = [
  "--from",
  "my-custom-mcp-server",
  "main"
]
env = {
  "MY_CUSTOM_VAR" = "value"
}
```

### 修改 Profile
```toml
[profiles.my_profile]
approval_policy = "on-request"
max_tokens = 10000
timeout = 900
custom_option = true
```

---

## 📚 参考资源

- [MCP 官方文档](https://modelcontextprotocol.io/)
- [Codex CLI 文档](https://openai.com/codex-cli)
- [Serena 仓库](https://github.com/oraios/serena)
