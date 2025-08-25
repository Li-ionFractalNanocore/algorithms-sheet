import heapq
from collections import defaultdict

def dijkstra(graph, start):
    """Dijkstra最短路径算法
    时间复杂度: O((V + E) log V), 空间复杂度: O(V)
    
    Args:
        graph: 图的邻接表表示 {节点: [(邻居, 权重), ...]}
        start: 起始节点
    
    Returns:
        distances: 从起始节点到所有节点的最短距离
    """
    distances = defaultdict(lambda: float('inf'))
    distances[start] = 0
    pq = [(0, start)]
    visited = set()
    
    while pq:
        current_distance, current = heapq.heappop(pq)
        
        if current in visited:
            continue
        
        visited.add(current)
        
        for neighbor, weight in graph[current]:
            distance = current_distance + weight
            
            if distance < distances[neighbor]:
                distances[neighbor] = distance
                heapq.heappush(pq, (distance, neighbor))
    
    return dict(distances)

def dijkstra_with_path(graph, start, end):
    """返回最短路径和距离
    """
    distances = defaultdict(lambda: float('inf'))
    distances[start] = 0
    previous = {}
    pq = [(0, start)]
    visited = set()
    
    while pq:
        current_distance, current = heapq.heappop(pq)
        
        if current == end:
            break
        
        if current in visited:
            continue
        
        visited.add(current)
        
        for neighbor, weight in graph[current]:
            distance = current_distance + weight
            
            if distance < distances[neighbor]:
                distances[neighbor] = distance
                previous[neighbor] = current
                heapq.heappush(pq, (distance, neighbor))
    
    # 重建路径
    path = []
    current = end
    while current is not None:
        path.append(current)
        current = previous.get(current)
    
    path.reverse()
    return distances[end], path if path[0] == start else []