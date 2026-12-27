from collections import deque
def shortest_path_length(graph, start, goal):
    """return the number of edges on a shortest path from start to goal"""
    if start not in graph or goal not in graph:
        return -1
    if start == goal:
        return 0
    queue = deque([(start, 0)])
    visited = {start}
    while queue:
        node, dist = queue.popleft()
        for neighbor in graph[node]:
            if neighbor == goal:
                return dist + 1
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append((neighbor, dist + 1))
    return -1


graph = {'A': ['B', 'C'], 'B': ['A', 'D'], 'C': ['A', 'E'], 'D': ['B'], 'E': ['C'], 'F': []}
assert shortest_path_length(graph, 'A', 'E') == 2
assert shortest_path_length(graph, 'A', 'A') == 0
assert shortest_path_length(graph, 'A', 'F') == -1
assert shortest_path_length(graph, 'A', 'Z') == -1
grid = {'S': ['A', 'B'], 'A': ['S', 'C'], 'B': ['S', 'C'], 'C': ['A', 'B', 'T'], 'T': ['C']}
assert shortest_path_length(grid, 'S', 'T') == 3
print("ok")