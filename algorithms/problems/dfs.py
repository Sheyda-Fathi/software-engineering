def dfs(graph, start):
    """return the DFS traversal order of a graph starting from `start`"""
    if start not in graph:
        return []
    visited = set()
    result = []
    def helper(node):
        visited.add(node)
        result.append(node)
        for neighbor in graph[node]:
            if neighbor not in visited:
                helper(neighbor)
    helper(start)
    return result


graph = {'A': ['B', 'C'], 'B': ['A', 'D'], 'C': ['A', 'E'], 'D': ['B'], 'E': ['C']}
assert dfs(graph, 'A') == ['A', 'B', 'D', 'C', 'E']
assert dfs({'A': []}, 'A') == ['A']
assert dfs({}, 'A') == []
cycle = {'1': ['2', '3'], '2': ['1', '4'], '3': ['1', '4'], '4': ['2', '3']}
assert dfs(cycle, '1') == ['1', '2', '4', '3']
print("ok")