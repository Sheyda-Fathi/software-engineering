from collections import deque
def bfs(graph, start):
    """return the BFS traversal order of a graph starting from `start """
    if start not in graph:
        return []
    queue = deque([start])
    visited = {start}
    result = []
    while queue:
        node = queue.popleft()
        result.append(node)
        for neighbor in graph[node]:
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(neighbor)
    return result


graph = {
    'A': ['B', 'C'],
    'B': ['A', 'D'],
    'C': ['A', 'E'],
    'D': ['B'],
    'E': ['C'],
}
assert bfs(graph, 'A') == ['A', 'B', 'C', 'D', 'E']
assert bfs({'A': []}, 'A') == ['A']
assert bfs({}, 'A') == []
print("ok")