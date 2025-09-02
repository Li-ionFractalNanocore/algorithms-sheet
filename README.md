# algorithms-sheet

这是一个算法模板项目，主要目标是整理我做过的算法题，将其中的核心算法写成模板，方便复习和查找。

## 项目结构

```
algorithms-sheet/
├── templates/                    # 核心算法模板
│   ├── data_structures/         # 数据结构
│   │   └── linked_list.py       # 链表相关算法
│   └── algorithms/              # 算法实现
│       ├── sorting/             # 排序算法
│       │   └── quick_sort.py    # 快速排序
│       ├── search/              # 搜索算法
│       │   └── binary_search.py # 二分搜索
│       ├── dynamic_programming/ # 动态规划
│       │   └── knapsack.py      # 背包问题
│       ├── graph/               # 图算法
│       │   └── dijkstra.py      # 最短路径
│       ├── string/              # 字符串算法
│       ├── matrix/              # 矩阵算法
│       │   └── diagonal_traversal.py # 对角线遍历
│       └── math/                # 数学算法
├── utils/                       # 工具函数
│   └── common.py               # 通用工具
└── docs/                       # 文档
```

## 使用方法

每个算法模板都包含：
- 同一问题的多个算法变种实现
- 每个函数独立的时间和空间复杂度分析
- 完整的doctest测试用例（正常情况和边界情况）
- 具体描述实现特点的函数命名
- 详细的中文注释和使用示例

## 测试验证

每个算法模板都包含内置的doctest测试用例：

```bash
# 运行单个模板的所有测试
python templates/algorithms/matrix/diagonal_traversal.py

# 输出示例：
# 18 tests in 4 items.
# 18 passed and 0 failed.
# Test passed.
```

```python
# 在代码中快速测试
from templates.algorithms.matrix.diagonal_traversal import diagonal_traversal_zigzag

matrix = [[1,2,3],[4,5,6],[7,8,9]]
result = diagonal_traversal_zigzag(matrix)
print(result)  # [1, 2, 4, 7, 5, 3, 6, 8, 9]
```