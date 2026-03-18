# Development Guide

## 1. 开发这套模板时的基本原则

1. 先维护主链路：`任务 → 修改 → 测试`
2. 再补增强层：`context builder / memory / vector / git automation`
3. 每次新增自动化时，都要保证失败时有明确回退路径

## 2. 修改优先级

建议按这个顺序维护：

1. `AGENTS.md`
2. `scripts/run_tests.ps1`
3. `scripts/ai_task.ps1`
4. `tools/context_builder.py`
5. `tools/` 下的其他辅助模块
6. 文档与示例

## 3. 什么时候该改脚本

### 应该改

- 你的业务项目测试命令不同
- 你要接入新的工作流约束
- 你要补充日志或审计信息

### 不应该急着改

- 只是想“显得更高级”
- 还没把当前链路跑通
- 还没验证现有实现是否真的成为瓶颈

## 4. 迁移到业务项目的建议步骤

1. 先复制 `AGENTS.md`
2. 再复制 `scripts/`
3. 再复制 `tools/`
4. 最后重写 `PROJECT_CONTEXT.md`

如果你要迁移“增强版”，不要漏掉：

5. `tools/context_builder.py`

## 5. 新增高级功能时的判断标准

只有满足以下任一条件，再考虑升级：

- 仓库已经很大，AI 经常定位失败
- 你有明确的重复痛点
- 你已经能稳定跑通现有流程

## 6. 推荐的提交粒度

尽量保持：

- 一次只改一个流程节点
- 一次只引入一种自动化能力
- 每次改动后都运行 `scripts/run_tests.ps1`
