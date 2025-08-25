def knapsack_01(weights, values, capacity):
    """0/1背包问题
    时间复杂度: O(n * capacity), 空间复杂度: O(n * capacity)
    """
    n = len(weights)
    dp = [[0 for _ in range(capacity + 1)] for _ in range(n + 1)]
    
    for i in range(1, n + 1):
        for w in range(1, capacity + 1):
            if weights[i-1] <= w:
                dp[i][w] = max(
                    dp[i-1][w],
                    dp[i-1][w - weights[i-1]] + values[i-1]
                )
            else:
                dp[i][w] = dp[i-1][w]
    
    return dp[n][capacity]

def knapsack_01_optimized(weights, values, capacity):
    """0/1背包问题 - 空间优化版本
    时间复杂度: O(n * capacity), 空间复杂度: O(capacity)
    """
    dp = [0] * (capacity + 1)
    
    for i in range(len(weights)):
        for w in range(capacity, weights[i] - 1, -1):
            dp[w] = max(dp[w], dp[w - weights[i]] + values[i])
    
    return dp[capacity]

def unbounded_knapsack(weights, values, capacity):
    """完全背包问题
    时间复杂度: O(n * capacity), 空间复杂度: O(capacity)
    """
    dp = [0] * (capacity + 1)
    
    for i in range(len(weights)):
        for w in range(weights[i], capacity + 1):
            dp[w] = max(dp[w], dp[w - weights[i]] + values[i])
    
    return dp[capacity]