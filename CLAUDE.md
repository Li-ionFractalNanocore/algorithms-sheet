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
    - **matrix/**: 矩阵算法（对角线遍历、螺旋遍历等）
    - **math/**: 数学算法和数论
- **utils/**: 通用工具函数和辅助类
- **docs/**: 文档文件

## 模板结构

每个算法模板遵循一致的格式：
- 带有描述性文档字符串的函数实现
- 每个函数独立的时间和空间复杂度分析
- 同一文件包含同一问题的多个算法变种（如对角线遍历的不同实现方式）
- 每个函数具有描述其实现特点的具体命名
- 完整的doctest测试用例覆盖正常和边界情况
- 清晰的变量命名和中文注释

## 开发指南

添加新算法模板时：

1. **文件组织**: 将算法放在 `templates/algorithms/` 下的相应类别目录中，或将数据结构放在 `templates/data_structures/` 下

2. **命名约定**: 使用描述性文件名（如 `binary_search.py`、`quick_sort.py`、`knapsack.py`）

3. **模板格式**: 包含：
   - 同一问题的多个算法变种实现
   - 每个函数独立的文档字符串，包含时间/空间复杂度：`时间复杂度: O(n), 空间复杂度: O(1)`
   - 每个函数具体描述其实现特点的命名（如`diagonal_traversal_zigzag`、`diagonal_traversal_bucket`）
   - 完整的doctest测试用例，包含正常情况和边界情况
   - 文件顶部的算法问题总体描述
   - 文件底部的doctest运行代码：`if __name__ == "__main__": import doctest; doctest.testmod(verbose=True)`

4. **Python 包结构**: 每个目录包含 `__init__.py` 以支持合适的导入，如：
   ```python
   from templates.algorithms.search.binary_search import binary_search
   from templates.algorithms.matrix.diagonal_traversal import diagonal_traversal_zigzag, diagonal_traversal_bucket
   from templates.data_structures.linked_list import ListNode
   ```

5. **通用工具**: 将可重用组件添加到 `utils/common.py` 中，如：
   - 用于二叉树问题的 TreeNode 类
   - 数组操作辅助工具
   - 计时装饰器

## 测试和验证

每个算法模板都包含内置的doctest测试用例，测试方式：

1. **运行单个模板文件的所有测试**：
   ```bash
   python templates/algorithms/matrix/diagonal_traversal.py
   ```

2. **在Python REPL中快速验证**：
   ```python
   from templates.algorithms.matrix.diagonal_traversal import diagonal_traversal_zigzag
   print(diagonal_traversal_zigzag([[1,2,3],[4,5,6],[7,8,9]]))
   ```

3. **运行特定函数的doctest**：
   ```python
   import doctest
   from templates.algorithms.matrix import diagonal_traversal
   doctest.run_docstring_examples(diagonal_traversal.diagonal_traversal_zigzag, globals(), verbose=True)
   ```

所有测试用例都覆盖正常情况和边界情况（如空矩阵、单元素矩阵等）。

## 导入模式

项目在模板结构内使用相对导入。使用模板时，使用 README.md 示例中显示的从项目根目录开始的绝对导入。