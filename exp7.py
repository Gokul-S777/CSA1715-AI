## Experiment 7: BFS
from collections import deque

graph = {"A": ["B", "C"], "B": ["D", "E"], "C": ["F"],
         "D": [], "E": ["F"], "F": []}

def bfs(start):
    visited = {start}
    q = deque([start])
    order = []
    while q:
        node = q.popleft()
        order.append(node)
        for n in graph[node]:
            if n not in visited:
                visited.add(n)
                q.append(n)
    return order

print("BFS traversal:", " -> ".join(bfs("A")))