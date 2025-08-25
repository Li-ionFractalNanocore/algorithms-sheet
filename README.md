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
│       └── math/                # 数学算法
├── utils/                       # 工具函数
│   └── common.py               # 通用工具
└── docs/                       # 文档
```

## 使用方法

每个算法模板都包含：
- 核心算法实现
- 时间和空间复杂度分析
- 使用示例和注释

## 导入模板

```python
# 导入数据结构
from templates.data_structures.linked_list import ListNode, reverse_linked_list

# 导入算法
from templates.algorithms.search.binary_search import binary_search
from templates.algorithms.sorting.quick_sort import quick_sort
from templates.algorithms.dynamic_programming.knapsack import knapsack_01

# 导入工具函数
from utils.common import timer_decorator, TreeNode
```