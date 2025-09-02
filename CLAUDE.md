# CLAUDE.md

本文件为 Claude Code (claude.ai/code) 在此仓库中工作时提供指导。

## 项目概述

这是一个算法模板仓库，旨在将核心算法实现整理为可重用的模板，便于快速回顾和参考。项目主要使用 Python 编写，专注于算法模板而非可执行应用程序。

## 架构

项目采用清晰的基于模板的架构：

- **templates/**: 按类别组织的核心算法模板
  - **data_structures/**: 基本数据结构实现和操作
  - **algorithms/**: 按类型划分的算法实现：
    - **sorting/**: 排序算法（快速排序等）
    - **search/**: 搜索算法（二分查找变种、DFS、BFS）
    - **dynamic_programming/**: 动态规划解决方案（背包问题、最长递增子序列等）
    - **graph/**: 图算法（Dijkstra、并查集等）
    - **string/**: 字符串处理算法（KMP、字典树等）
    - **math/**: 数学算法和数论
- **utils/**: 通用工具函数和辅助类
- **docs/**: 文档文件

## 模板结构

每个算法模板遵循一致的格式：
- 带有描述性文档字符串的函数实现
- 中文注释中的时间和空间复杂度分析
- 适用时包含同一算法的多个变种（如二分查找的左右边界）
- 清晰的变量命名和注释

## 开发指南

添加新算法模板时：

1. **文件组织**: 将算法放在 `templates/algorithms/` 下的相应类别目录中，或将数据结构放在 `templates/data_structures/` 下

2. **命名约定**: 使用描述性文件名（如 `binary_search.py`、`quick_sort.py`、`knapsack.py`）

3. **模板格式**: 包含：
   - 核心算法实现
   - 文档字符串中的时间/空间复杂度：`时间复杂度: O(n), 空间复杂度: O(1)`
   - 相关时包含多个变种
   - 用于清晰说明的中文注释

4. **Python 包结构**: 每个目录包含 `__init__.py` 以支持合适的导入，如：
   ```python
   from templates.algorithms.search.binary_search import binary_search
   from templates.data_structures.linked_list import ListNode
   ```

5. **通用工具**: 将可重用组件添加到 `utils/common.py` 中，如：
   - 用于二叉树问题的 TreeNode 类
   - 数组操作辅助工具
   - 计时装饰器

## 测试和验证

由于这是一个模板仓库，测试通过以下方式进行：
- 手动验证算法正确性
- 使用测试用例运行单个模板文件
- 使用 Python REPL 进行快速验证：`python3 -c "from templates.algorithms.search.binary_search import binary_search; print(binary_search([1,2,3,4,5], 3))"`

## 导入模式

项目在模板结构内使用相对导入。使用模板时，使用 README.md 示例中显示的从项目根目录开始的绝对导入。