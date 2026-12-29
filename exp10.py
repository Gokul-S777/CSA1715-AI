## Experiment 10: A* Algorithm
import heapq

graph = {"A": {"B": 1, "C": 4}, "B": {"C": 2, "D": 5},
         "C": {"D": 1}, "D": {}}
h = {"A": 3, "B": 2, "C": 1, "D": 0}

def astar(start, goal):
    pq = [(h[start], 0, start, [start])]
    best = {start: 0}
    while pq:
        f, g, node, path = heapq.heappop(pq)
        if node == goal:
            return path, g
        for n, w in graph[node].items():
            new_g = g + w
            if new_g < best.get(n, float("inf")):
                best[n] = new_g
                heapq.heappush(pq, (new_g + h[n], new_g, n, path + [n]))
    return None, None

path, cost = astar("A", "D")
print("Path:", " -> ".join(path))
print("Cost:", cost)