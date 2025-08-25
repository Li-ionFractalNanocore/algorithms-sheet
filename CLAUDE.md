# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

This is an algorithms template repository (算法模板项目) designed to organize core algorithm implementations as reusable templates for quick review and reference. The project is primarily written in Python and focuses on algorithm templates rather than executable applications.

## Architecture

The project follows a clean template-based architecture:

- **templates/**: Core algorithm templates organized by category
  - **data_structures/**: Basic data structure implementations and operations
  - **algorithms/**: Algorithm implementations divided by type:
    - **sorting/**: Sorting algorithms (quick sort, etc.)
    - **search/**: Search algorithms (binary search variants, DFS, BFS)
    - **dynamic_programming/**: DP solutions (knapsack, LIS, etc.)
    - **graph/**: Graph algorithms (Dijkstra, Union-Find, etc.)
    - **string/**: String processing algorithms (KMP, Trie, etc.)
    - **math/**: Mathematical algorithms and number theory
- **utils/**: Common utility functions and helper classes
- **docs/**: Documentation files

## Template Structure

Each algorithm template follows a consistent format:
- Function implementation with descriptive docstrings
- Time and space complexity analysis in Chinese comments
- Multiple variants of the same algorithm when applicable (e.g., binary search with left/right bounds)
- Clear variable naming and comments

## Development Guidelines

When adding new algorithm templates:

1. **File Organization**: Place algorithms in the appropriate category directory under `templates/algorithms/` or data structures under `templates/data_structures/`

2. **Naming Convention**: Use descriptive filenames (e.g., `binary_search.py`, `quick_sort.py`, `knapsack.py`)

3. **Template Format**: Include:
   - Core algorithm implementation
   - Time/space complexity in docstrings: `时间复杂度: O(n), 空间复杂度: O(1)`
   - Multiple variants when relevant
   - Chinese comments for clarity

4. **Python Package Structure**: Each directory contains `__init__.py` to enable proper imports like:
   ```python
   from templates.algorithms.search.binary_search import binary_search
   from templates.data_structures.linked_list import ListNode
   ```

5. **Common Utilities**: Add reusable components to `utils/common.py` such as:
   - TreeNode class for binary tree problems
   - Array manipulation helpers
   - Timing decorators

## Testing and Validation

Since this is a template repository, testing is done through:
- Manual verification of algorithm correctness
- Running individual template files with test cases
- Using Python REPL for quick validation: `python3 -c "from templates.algorithms.search.binary_search import binary_search; print(binary_search([1,2,3,4,5], 3))"`

## Import Patterns

The project uses relative imports within the templates structure. When working with templates, use absolute imports from the project root as shown in the README.md examples.