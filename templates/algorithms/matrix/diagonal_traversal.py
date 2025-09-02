"""
矩阵对角线遍历算法

将二维矩阵按对角线方向遍历，从左上角到右下角，先向右上方向遍历，再向左下方向遍历，交替进行。
适用于需要特定顺序访问矩阵元素的场景。
"""

from typing import List


def diagonal_traversal_zigzag(matrix: List[List[int]]) -> List[int]:
    """
    之字形对角线遍历 - 使用方向标识的实现方式
    
    通过交替改变遍历方向实现之字形遍历效果
    
    时间复杂度: O(m*n)，其中m为矩阵行数，n为矩阵列数
    空间复杂度: O(1)，不考虑结果数组的空间
    
    Args:
        matrix: 二维矩阵，m行n列
        
    Returns:
        按对角线顺序遍历的一维数组
        
    Example:
        >>> matrix = [[1,2,3],[4,5,6],[7,8,9]]
        >>> diagonal_traversal_zigzag(matrix)
        [1, 2, 4, 7, 5, 3, 6, 8, 9]
        >>> matrix = [[1,2],[3,4]]
        >>> diagonal_traversal_zigzag(matrix)
        [1, 2, 3, 4]
        >>> diagonal_traversal_zigzag([[1]])
        [1]
        >>> diagonal_traversal_zigzag([])
        []
    """
    if not matrix or not matrix[0]:
        return []
    
    result = []
    m, n = len(matrix), len(matrix[0])  # 矩阵的行数和列数
    total_diagonals = m + n - 1  # 总共的对角线数量
    direction = -1  # 方向标识，1表示向右上，-1表示向左下
    
    # 遍历每条对角线
    for i in range(total_diagonals):
        direction = -direction  # 交替方向
        
        if direction == 1:  # 向右上方向
            # 确定起始位置：优先从左边界开始，如果超出则从下边界开始
            x = min(m - 1, i)
            y = i - x
        else:  # 向左下方向
            # 确定起始位置：优先从上边界开始，如果超出则从右边界开始
            y = min(n - 1, i)
            x = i - y
        
        # 沿当前对角线遍历
        while 0 <= x < m and 0 <= y < n:
            result.append(matrix[x][y])
            x -= direction  # 根据方向调整行坐标
            y += direction  # 根据方向调整列坐标
            
    return result


def diagonal_traversal_collect_reverse(matrix: List[List[int]]) -> List[int]:
    """
    对角线遍历 - 收集后反转的实现方式
    
    先收集每条对角线的所有元素，然后根据对角线索引决定是否反转
    
    时间复杂度: O(m*n)，其中m为矩阵行数，n为矩阵列数  
    空间复杂度: O(min(m,n))，临时存储单条对角线元素
    
    Args:
        matrix: 二维矩阵，m行n列
        
    Returns:
        按对角线顺序遍历的一维数组
        
    Example:
        >>> matrix = [[1,2,3],[4,5,6],[7,8,9]]
        >>> diagonal_traversal_collect_reverse(matrix)
        [1, 2, 4, 7, 5, 3, 6, 8, 9]
        >>> matrix = [[1,2],[3,4]]
        >>> diagonal_traversal_collect_reverse(matrix)
        [1, 2, 3, 4]
        >>> diagonal_traversal_collect_reverse([[5]])
        [5]
        >>> diagonal_traversal_collect_reverse([])
        []
    """
    if not matrix or not matrix[0]:
        return []
    
    result = []
    m, n = len(matrix), len(matrix[0])
    
    # 遍历所有对角线
    for diagonal in range(m + n - 1):
        temp = []
        
        # 计算对角线的起始位置
        start_row = max(0, diagonal - n + 1)
        
        # 收集当前对角线的元素
        row, col = start_row, diagonal - start_row
        while row < m and col >= 0:
            temp.append(matrix[row][col])
            row += 1
            col -= 1
        
        # 根据对角线索引决定遍历方向
        if diagonal % 2 == 0:
            result.extend(temp[::-1])  # 偶数索引对角线：反转
        else:
            result.extend(temp)  # 奇数索引对角线：正序
            
    return result


def diagonal_traversal_bucket(matrix: List[List[int]]) -> List[int]:
    """
    对角线遍历 - 基于桶分组的实现方式
    
    先顺序遍历整个矩阵，将元素按对角线索引分桶存储，最后按桶顺序组合结果
    对角线索引计算公式：i + j (同一条对角线上的元素 i+j 相等)
    
    时间复杂度: O(m*n)，其中m为矩阵行数，n为矩阵列数
    空间复杂度: O(m*n)，需要存储所有桶的元素
    
    Args:
        matrix: 二维矩阵，m行n列
        
    Returns:
        按对角线顺序遍历的一维数组
        
    Example:
        >>> matrix = [[1,2,3],[4,5,6],[7,8,9]]
        >>> diagonal_traversal_bucket(matrix)
        [1, 2, 4, 7, 5, 3, 6, 8, 9]
        >>> matrix = [[1,2],[3,4]]
        >>> diagonal_traversal_bucket(matrix)
        [1, 2, 3, 4]
        >>> diagonal_traversal_bucket([[7]])
        [7]
        >>> diagonal_traversal_bucket([])
        []
    """
    if not matrix or not matrix[0]:
        return []
    
    m, n = len(matrix), len(matrix[0])
    # 创建桶，每个桶存储一条对角线上的元素
    # 桶的数量为 m + n - 1（对角线的总数）
    buckets = [[] for _ in range(m + n - 1)]
    
    # 顺序遍历矩阵，将每个元素分配到对应的桶中
    for i in range(m):
        for j in range(n):
            diagonal_index = i + j  # 计算对角线索引
            # 将元素和位置信息一起存储，用于后续排序
            buckets[diagonal_index].append((matrix[i][j], i, j))
    
    result = []
    # 按对角线顺序处理每个桶
    for diagonal_idx, bucket in enumerate(buckets):
        if diagonal_idx % 2 == 0:
            # 偶数索引对角线：按行坐标降序排列（实现向右上遍历效果）
            bucket.sort(key=lambda x: -x[1])
        else:
            # 奇数索引对角线：按行坐标升序排列（实现向左下遍历效果）
            bucket.sort(key=lambda x: x[1])
        
        # 提取排序后的元素值
        for value, _, _ in bucket:
            result.append(value)
    
    return result


if __name__ == "__main__":
    import doctest
    doctest.testmod(verbose=True)