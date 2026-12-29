## Experiment 8: DFS
graph = {"A": ["B", "C"], "B": ["D", "E"], "C": ["F"],
         "D": [], "E": ["F"], "F": []}

def dfs(node, visited):
    visited.append(node)
    for n in graph[node]:
        if n not in visited:
            dfs(n, visited)
    return visited

print("DFS traversal:", " -> ".join(dfs("A", [])))