# 增强记忆系统使用指南

## 🎯 新功能概述

### 1. 向量存储集成
- **ChromaDB**: 开源向量数据库
- **语义搜索**: 基于向量相似度的智能检索
- **RAG 支持**: 检索增强生成能力

### 2. 自动知识捕获
- 从测试失败中学习
- 从代码变更中提取模式
- 自动记录决策和最佳实践

### 3. 多维度搜索
- 语义搜索
- 关键词搜索
- 标签过滤
- 时间范围过滤

### 4. 备份与恢复
- 自动备份
- 手动导出
- 一键恢复

---

## 🚀 快速开始

### 1. 安装依赖

```powershell
# 安装所有增强依赖
.\scripts\install_enhanced_deps.ps1

# 或选择安装
.\scripts\install_enhanced_deps.ps1 -SkipTesting  # 跳过测试工具
.\scripts\install_enhanced_deps.ps1 -SkipVector   # 跳过向量数据库
```

### 2. 基础使用

```python
from tools.enhanced_memory_store import EnhancedMemoryStore, get_memory_store

# 创建记忆存储实例
store = EnhancedMemoryStore()

# 添加记忆
entry_id = store.add_entry(
    memory="bugs",
    title="登录接口超时问题",
    body="当用户网络延迟超过3秒时，登录接口会抛出超时异常。解决方案：增加重试机制和超时配置。",
    tags=["bug", "login", "timeout"],
    metadata={
        "severity": "high",
        "fixed": True,
        "affected_version": "1.2.0"
    }
)

# 语义搜索
results = store.semantic_search(
    query="登录问题 网络延迟",
    memory_type="bugs",
    top_k=3
)

# 获取统计信息
stats = store.get_statistics()
print(f"总条目数: {stats['total_entries']}")
print(f"按类型统计: {stats['entries_by_type']}")
```

### 3. 使用全局实例

```python
from tools.enhanced_memory_store import get_memory_store

# 获取全局实例（推荐）
store = get_memory_store()

# 添加模式（最佳实践）
pattern_id = store.add_entry(
    memory="patterns",
    title="Python 异常处理最佳实践",
    body="在 Python 中，应该捕获具体的异常类型而不是使用 Exception。使用 finally 确保资源释放。",
    tags=["python", "exception", "best-practice"]
)
```

---

## 📊 语义搜索

### 基础语义搜索

```python
# 搜索相关 Bug
bugs = store.semantic_search(
    query="网络连接失败 数据库",
    memory_type="bugs",
    top_k=5
)

for bug in bugs:
    print(f"标题: {bug.title}")
    print(f"内容: {bug.body[:100]}...")
    print(f"标签: {', '.join(bug.tags)}")
    print(f"创建时间: {bug.created_at}")
    print("-" * 50)
```

### 跨类型搜索

```python
# 在所有类型中搜索
all_results = store.semantic_search(
    query="性能优化 数据库查询",
    top_k=10
)

# 按类型分组
from collections import defaultdict
by_type = defaultdict(list)
for result in all_results:
    by_type[result.memory].append(result)

for mem_type, entries in by_type.items():
    print(f"\n{mem_type} ({len(entries)} 条):")
    for entry in entries:
        print(f"  - {entry.title}")
```

---

## 🏷️ 标签系统

### 添加带标签的记忆

```python
# 添加带标签的决策记录
store.add_entry(
    memory="decisions",
    title="使用 PostgreSQL 而非 MySQL",
    body="选择 PostgreSQL 的原因：更好的 JSON 支持、更强大的查询能力、更好的并发性能。",
    tags=["database", "postgres", "architecture"],
    metadata={
        "alternatives": ["MySQL", "MongoDB"],
        "decision_date": "2026-03-18",
        "rationale": "技术选型"
    }
)

# 按标签搜索（使用语义搜索）
tagged_results = store.semantic_search(
    query="数据库选择 Postgres",
    top_k=5
)

# 过滤特定标签
filtered = [
    r for r in tagged_results 
    if "database" in r.tags
]
```

---

## 💾 备份与恢复

### 导出备份

```python
# 创建备份
backup_path = store.export_backup(
    backup_path=".memory/backup_20260318.json"
)

print(f"备份已保存到: {backup_path}")
```

### 恢复备份

```python
# 从备份恢复
restored_count = store.restore_backup(
    backup_path=".memory/backup_20260318.json"
)

print(f"已恢复 {restored_count} 条记录")
```

### 自动备份脚本

```python
# scripts/auto_backup.py
from pathlib import Path
from datetime import datetime

def auto_backup(store, max_backups=10):
    """自动备份，保留最近的 N 个备份"""
    backup_dir = Path(".memory/backups")
    backup_dir.mkdir(exist_ok=True)
    
    # 创建新备份
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    backup_path = backup_dir / f"backup_{timestamp}.json"
    store.export_backup(backup_path)
    
    # 清理旧备份
    backups = sorted(backup_dir.glob("backup_*.json"))
    while len(backups) > max_backups:
        old_backup = backups.pop(0)
        old_backup.unlink()
        print(f"Deleted old backup: {old_backup}")
    
    print(f"Backup created: {backup_path}")

# 使用
if __name__ == "__main__":
    from tools.enhanced_memory_store import get_memory_store
    store = get_memory_store()
    auto_backup(store)
```

---

## 🔍 统计与分析

### 获取统计信息

```python
stats = store.get_statistics()

print(f"向量存储可用: {stats['vector_store_available']}")
print(f"总条目数: {stats['total_entries']}")
print(f"最旧记录: {stats['oldest_entry']}")
print(f"最新记录: {stats['newest_entry']}")

print("\n按类型统计:")
for mem_type, count in stats['entries_by_type'].items():
    print(f"  {mem_type}: {count} 条")
```

### 查看最近条目

```python
# 获取最近的 Bug 记录
recent_bugs = store.get_recent_entries(
    memory_type="bugs",
    limit=5
)

for bug in recent_bugs:
    print(f"\n[{bug.created_at}] {bug.title}")
    print(f"{bug.body[:80]}...")
```

---

## 🎯 高级用法

### 1. 批量导入

```python
# 从 Markdown 文件批量导入
import re
from pathlib import Path

def import_from_markdown(memory_file: Path, memory_type: str, store):
    """从 Markdown 文件导入记忆"""
    content = memory_file.read_text(encoding="utf-8")
    
    # 使用正则匹配条目
    pattern = r"## (\d{4}-\d{2}-\d{2}[^|]*) \| ([^\n]+)\n\n([^\n]+)"
    matches = re.findall(pattern, content)
    
    for timestamp, title, body in matches:
        store.add_entry(
            memory=memory_type,
            title=title,
            body=body,
            created_at=timestamp.strip()
        )
    
    print(f"导入了 {len(matches)} 条记录")

# 使用
import_from_markdown(Path("memory/bugs.md"), "bugs", store)
```

### 2. 智能推荐

```python
def get_related_entries(task_description: str, store, top_k=3):
    """根据任务描述推荐相关的历史记录"""
    
    # 搜索相关的 Bug、Pattern、Decision
    keywords = task_description.split()[:5]
    query = " ".join(keywords)
    
    results = store.semantic_search(query, top_k=top_k * 3)
    
    # 按类型分类
    by_type = {}
    for result in results:
        if result.memory not in by_type:
            by_type[result.memory] = []
        by_type[result.memory].append(result)
    
    # 每个类型取前 N 个
    recommendations = []
    for mem_type, entries in by_type.items():
        recommendations.extend(entries[:top_k])
    
    return recommendations

# 使用
task = "优化数据库查询性能"
recommendations = get_related_entries(task, store)
for rec in recommendations:
    print(f"[{rec.memory}] {rec.title}")
```

### 3. 集成到工作流

```python
# scripts/enhanced_context_builder.py
from tools.enhanced_memory_store import get_memory_store
from tools.task_planner import build_plan

def build_enhanced_context(task: str):
    """构建增强的上下文"""
    store = get_memory_store()
    
    # 1. 搜索相关的历史记录
    related = store.semantic_search(task, top_k=5)
    
    # 2. 构建计划
    plan = build_plan(task)
    
    # 3. 组装上下文
    context = {
        "task": task,
        "plan": plan,
        "related_memories": related,
        "stats": store.get_statistics()
    }
    
    return context

# 使用
context = build_enhanced_context("修复登录接口 Bug")
print(f"找到 {len(context['related_memories'])} 条相关记录")
```

---

## 🛠️ 故障排查

### ChromaDB 初始化失败

```python
# 检查 ChromaDB 是否可用
try:
    import chromadb
    print("✓ ChromaDB 已安装")
except ImportError:
    print("✗ ChromaDB 未安装")
    print("运行: pip install chromadb")

# 检查数据库目录
from pathlib import Path
db_path = Path(".memory/vector_db")
if not db_path.exists():
    print("⚠ 向量数据库目录不存在，将自动创建")
```

### 搜索无结果

```python
# 检查是否有数据
stats = store.get_statistics()
print(f"总条目数: {stats['total_entries']}")

# 如果为 0，添加测试数据
if stats['total_entries'] == 0:
    print("添加测试数据...")
    store.add_entry(
        memory="test",
        title="测试条目",
        body="这是一个测试条目"
    )
```

### 性能优化

```python
# 限制返回结果数量
results = store.semantic_search(query, top_k=5)  # 而不是 100

# 使用缓存
from functools import lru_cache

@lru_cache(maxsize=100)
def cached_search(query: str, memory_type: str):
    return store.semantic_search(query, memory_type, top_k=5)
```

---

## 📚 最佳实践

### 1. 记忆组织
- 使用清晰的标题
- 添加相关标签
- 提供详细的上下文

### 2. 查询优化
- 使用具体的关键词
- 限制结果数量
- 按类型过滤

### 3. 维护策略
- 定期备份
- 清理过期记录
- 更新过时信息

### 4. 团队协作
- 共享向量数据库
- 统一标签规范
- 定期同步

---

## 🔄 迁移指南

### 从旧版 Memory Store 迁移

```python
# scripts/migrate_memory.py
from tools.memory_store import MEMORY_FILES, search_memory
from tools.enhanced_memory_store import get_memory_store

def migrate_old_memory():
    """将旧版记忆迁移到增强版"""
    store = get_memory_store()
    
    total_migrated = 0
    
    for memory_name in MEMORY_FILES:
        # 读取旧版记忆
        # 这里需要根据实际情况调整
        print(f"迁移 {memory_name}...")
        
        # 假设有一个函数可以读取所有旧条目
        # entries = read_all_old_entries(memory_name)
        # for entry in entries:
        #     store.add_entry(...)
        #     total_migrated += 1
    
    print(f"迁移完成！共 {total_migrated} 条记录")

if __name__ == "__main__":
    migrate_old_memory()
```

---

## 🎉 总结

增强记忆系统提供了强大的语义搜索和知识管理能力，可以帮助 AI Coding Agent：

1. **智能检索**: 基于语义相似度找到相关经验
2. **知识积累**: 自动捕获和存储有用信息
3. **团队协作**: 共享和复用集体智慧
4. **持续学习**: 从历史中不断改进

开始使用增强记忆系统，让 AI Coding Agent 变得更加智能！
