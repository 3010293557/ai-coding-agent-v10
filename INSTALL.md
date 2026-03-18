# Installation Guide

## 1. 目标读者

本文档面向两类人：

1. 想在 **Windows + PowerShell** 下直接使用这套模板的人
2. 想把这套模板迁移到自己业务项目里的人

当前仓库已经按 **Windows 原生工作流** 做了适配；如果你长期使用 Linux/WSL 工具链，也可以迁移到 WSL2 中运行。

## 2. 环境要求

### 必需组件

| 组件 | 用途 | 当前是否必需 |
| --- | --- | --- |
| Python 3.10+ | 运行 `tools/` 与测试 | 是 |
| Git | 仓库管理、`codex exec`、提交/PR | 是 |
| Node.js / npm | 安装 Codex CLI | 是 |
| `uv` / `uvx` | 启动 Serena MCP | 是 |
| `ripgrep` | 快速文本搜索 | 是 |
| Codex CLI | 核心 AI agent | 是 |
| GitHub CLI | 创建 PR | 否 |

### 当前本机已确认状态

结合当前环境检查结果：

- 已存在：`python`、`git`、`npm`、`uv`、`ripgrep`
- 当前模板已按 **本机 PowerShell 优先** 的策略实现

## 3. 安装基础依赖

### 3.1 安装 Python

如果未安装，请安装 Python 3.10 或更高版本，并确保命令可用：

```powershell
python --version
```

### 3.2 安装 Git

```powershell
git --version
```

### 3.3 安装 Node.js / npm

```powershell
node --version
npm --version
```

### 3.4 安装 uv

```powershell
uv --version
uvx --version
```

### 3.5 安装 ripgrep

```powershell
rg --version
```

## 4. 安装 Codex CLI

根据 OpenAI 官方文档，使用 npm 全局安装：

```powershell
npm install -g @openai/codex
codex --version
```

安装后登录：

```powershell
codex login
```

你也可以使用 API Key 模式，但如果你日常就是用 ChatGPT 账号，推荐先使用登录方式。

## 5. 配置 Serena

### 5.1 复制项目级配置

```powershell
Copy-Item .codex\config.toml.example .codex\config.toml
```

这个配置会告诉 Codex：

- 使用 `gpt-5-codex`
- 在项目里采用 `workspace-write`
- 通过 `uvx` 启动 Serena MCP server

### 5.2 Serena 项目初始化

如果你把这套模板用于真实代码仓库，可在目标仓库执行 Serena 初始化。

示例命令：

```powershell
uvx --from git+https://github.com/oraios/serena serena project generate-yml
```

注意：

- Serena 更适合在 **真实代码仓库** 中激活
- 像当前这个模板仓库，如果只有文档和脚本，Serena 可能不会像业务项目那样发挥全部语义能力

## 6. 初始化仓库

如果当前目录还不是 git 仓库：

```powershell
git init
```

建议接着配置你的远端仓库：

```powershell
git remote add origin <your-repo-url>
```

## 7. PowerShell 执行策略

如果你第一次运行 `.ps1` 脚本，可能会遇到执行策略限制。推荐只对当前用户开放脚本执行：

```powershell
Set-ExecutionPolicy -Scope CurrentUser RemoteSigned
```

如果你不想全局调整，也可以始终用以下方式运行：

```powershell
powershell -ExecutionPolicy Bypass -File .\scripts\start_agent.ps1
```

## 8. 验证安装

### 8.1 环境检查

```powershell
powershell -ExecutionPolicy Bypass -File .\scripts\start_agent.ps1
```

### 8.2 运行自动化测试

```powershell
powershell -ExecutionPolicy Bypass -File .\scripts\run_tests.ps1
```

### 8.3 验证任务拆解工具

```powershell
python .\tools\task_planner.py --task "为订单模块增加缓存" --format markdown
```

### 8.4 验证轻量语义索引

```powershell
python .\tools\vector_index.py --source . --output .ai\index.json
python .\tools\vector_search.py "task planner"
```

## 9. 可选组件安装

### 9.1 GitHub CLI

如果你要用 `scripts/auto_pr.ps1`：

```powershell
gh --version
gh auth login
```

## 10. 推荐安装顺序

最稳妥的顺序如下：

1. 安装 Python / Git / Node / uv / ripgrep
2. 安装 Codex CLI 并登录
3. 复制 `.codex/config.toml.example`
4. 执行 `git init`
5. 运行 `start_agent.ps1`
6. 运行 `run_tests.ps1`
7. 再开始第一次 AI 任务

## 11. 部署到真实项目的建议

如果你要把当前模板迁移到业务项目，不建议整仓库直接覆盖。更推荐：

1. 先复制 `AGENTS.md`
2. 再复制 `scripts/` 与 `tools/`
3. 根据业务项目修改 `PROJECT_CONTEXT.md`
4. 把 `run_tests.ps1` 改成业务项目真实测试命令

## 12. 官方参考

安装和配置时，建议同时参考这些官方文档：

- OpenAI Codex CLI Docs: https://developers.openai.com/codex/cli
- OpenAI Codex CLI GitHub: https://github.com/openai/codex
- Serena Docs: https://oraios.github.io/serena/
- Serena GitHub: https://github.com/oraios/serena
