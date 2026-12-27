def count_components(graph):
    """return the number of connected components of an undirected graph"""
    visited = set()
    count = 0
    def dfs(node):
        visited.add(node)
        for neighbor in graph[node]:
            if neighbor not in visited:
                dfs(neighbor)
    for node in graph:
        if node not in visited:
            count += 1
            dfs(node)
    return count


assert count_components({'A': ['B'], 'B': ['A'], 'C': []}) == 2
assert count_components({1: [2], 2: [1, 3], 3: [2], 4: [5], 5: [4], 6: []}) == 3
assert count_components({}) == 0
assert count_components({'X': []}) == 1
print("ok")