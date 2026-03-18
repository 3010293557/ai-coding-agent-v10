# 测试套件增强说明

## 🎯 新功能

### 1. 测试覆盖率统计
- 自动计算代码覆盖率
- 生成 HTML 和 XML 报告
- 设置最低覆盖率阈值

### 2. 测试类型分类
- **单元测试**: 测试单个函数/方法
- **集成测试**: 测试组件间交互
- **性能测试**: 测试执行性能

### 3. 测试报告
- HTML 格式的可视化报告
- XML 格式的机器可读报告
- 终端彩色输出

### 4. 性能监控
- 测试执行时间统计
- 性能瓶颈识别

---

## 🚀 使用方法

### 基础测试
```powershell
# 运行所有测试
.\scripts\run_tests_enhanced.ps1

# 详细输出
.\scripts\run_tests_enhanced.ps1 -Verbose
```

### 带覆盖率测试
```powershell
# 生成覆盖率报告
.\scripts\run_tests_enhanced.ps1 -Coverage

# 自定义最低覆盖率（默认 80%）
.\scripts\run_tests_enhanced.ps1 -Coverage -MinCoverage 90
```

### 集成测试
```powershell
# 只运行集成测试
.\scripts\run_tests_enhanced.ps1 -Integration

# 集成测试 + 覆盖率
.\scripts\run_tests_enhanced.ps1 -Integration -Coverage
```

### 性能测试
```powershell
# 运行性能测试
.\scripts\run_tests_enhanced.ps1 -Performance

# 性能测试 + 详细输出
.\scripts\run_tests_enhanced.ps1 -Performance -Verbose
```

### 自定义测试模式
```powershell
# 指定测试文件模式
.\scripts\run_tests_enhanced.ps1 -Pattern "test_memory*.py"

# 完整参数组合
.\scripts\run_tests_enhanced.ps1 -Coverage -Verbose -Integration -MinCoverage 85
```

---

## 📁 测试目录结构

```
tests/
├── __init__.py
├── unit/                    # 单元测试
│   ├── test_task_planner.py
│   ├── test_memory_store.py
│   └── test_context_builder.py
├── integration/             # 集成测试
│   ├── test_git_integration.py
│   └── test_vector_integration.py
├── performance/             # 性能测试
│   ├── test_task_planner_perf.py
│   └── test_memory_perf.py
└── fixtures/                # 测试夹具
    ├── sample_data.json
    └── mock_responses.py
```

---

## 📊 测试报告

### 报告位置
测试报告保存在 `test-reports/` 目录：
- `test_report_YYYYMMDD_HHmmss.html` - HTML 格式报告
- `coverage_YYYYMMDD_HHmmss.xml` - XML 覆盖率报告
- `coverage_YYYYMMDD_HHmmss/index.html` - HTML 覆盖率报告

### 查看报告
```powershell
# 打开最新的 HTML 报告
$latest = Get-ChildItem test-reports\test_report_*.html | Sort-Object LastWriteTime -Descending | Select-Object -First 1
Start-Process $latest.FullName

# 打开覆盖率报告
$coverage = Get-ChildItem test-reports\coverage_*\index.html | Sort-Object LastWriteTime -Descending | Select-Object -First 1
if ($coverage) {
    Start-Process $coverage.FullName
}
```

---

## 🎨 测试示例

### 单元测试示例
```python
# tests/unit/test_task_planner.py
import unittest
from tools.task_planner import build_plan, PlanStep

class TestTaskPlanner(unittest.TestCase):
    def test_build_plan_basic(self):
        """测试基本任务规划"""
        task = "Fix login bug"
        plan = build_plan(task)
        self.assertIsInstance(plan, list)
        self.assertEqual(len(plan), 6)  # 默认6个步骤
    
    def test_build_plan_with_custom_titles(self):
        """测试自定义步骤标题"""
        task = "Add new feature"
        plan = build_plan(task)
        self.assertTrue(all(isinstance(step, PlanStep) for step in plan))
```

### 集成测试示例
```python
# tests/integration/test_git_integration.py
import unittest
from tools.git_analyzer import read_recent_commits

class TestGitIntegration(unittest.TestCase):
    def test_read_recent_commits(self):
        """测试读取 Git 历史"""
        commits = read_recent_commits(".", limit=5)
        self.assertIsInstance(commits, list)
        self.assertLessEqual(len(commits), 5)
```

### 性能测试示例
```python
# tests/performance/test_task_planner_perf.py
import unittest
import time
from tools.task_planner import build_plan

class TestTaskPlannerPerformance(unittest.TestCase):
    def test_performance_large_task(self):
        """测试大任务处理性能"""
        large_task = "A" * 10000  # 10KB 任务描述
        
        start_time = time.time()
        plan = build_plan(large_task)
        duration = time.time() - start_time
        
        self.assertLess(duration, 1.0, "Task planning should complete in < 1 second")
```

---

## 🔧 安装测试依赖

```bash
# 安装 pytest 和 coverage
pip install pytest pytest-cov pytest-html pytest-xdist

# 安装性能测试工具
pip install pytest-benchmark

# 安装集成测试工具
pip install pytest-mock requests-mock
```

---

## 📈 持续集成配置

### GitHub Actions 示例
```yaml
name: Tests

on: [push, pull_request]

jobs:
  test:
    runs-on: windows-latest
    steps:
      - uses: actions/checkout@v2
      - name: Set up Python
        uses: actions/setup-python@v2
        with:
          python-version: '3.10'
      - name: Install dependencies
        run: |
          pip install -r requirements.txt
          pip install pytest pytest-cov
      - name: Run tests with coverage
        run: |
          python -m pytest tests/ --cov=tools --cov-report=xml
      - name: Upload coverage to Codecov
        uses: codecov/codecov-action@v2
        with:
          file: ./coverage.xml
```

---

## 🎯 最佳实践

### 1. 测试命名规范
- 测试文件: `test_*.py`
- 测试类: `Test*`
- 测试方法: `test_*`

### 2. 测试组织
- 每个功能模块对应一个测试文件
- 相关测试放在同一个测试类中
- 使用描述性的测试名称

### 3. 测试覆盖率
- 保持 80% 以上的代码覆盖率
- 关键路径 100% 覆盖
- 定期审查未覆盖的代码

### 4. 测试速度
- 单元测试应该快速（< 1秒）
- 集成测试可以稍慢（< 10秒）
- 性能测试单独运行

### 5. 测试独立性
- 每个测试应该独立运行
- 不依赖执行顺序
- 使用 setUp/tearDown 清理资源

---

## 🐛 调试测试

### 运行单个测试
```powershell
# 运行单个测试文件
python -m unittest tests.unit.test_task_planner

# 运行单个测试类
python -m unittest tests.unit.test_task_planner.TestTaskPlanner

# 运行单个测试方法
python -m unittest tests.unit.test_task_planner.TestTaskPlanner.test_build_plan_basic
```

### 使用 pdb 调试
```python
import unittest
import pdb

class TestTaskPlanner(unittest.TestCase):
    def test_build_plan_basic(self):
        pdb.set_trace()  # 设置断点
        plan = build_plan("Test task")
        self.assertIsNotNone(plan)
```

---

## 📚 参考资源

- [unittest 文档](https://docs.python.org/3/library/unittest.html)
- [pytest 文档](https://docs.pytest.org/)
- [coverage.py 文档](https://coverage.readthedocs.io/)
