## Experiment 9: Travelling Salesman
from itertools import permutations

dist = [[0, 10, 15, 20],
        [10, 0, 35, 25],
        [15, 35, 0, 30],
        [20, 25, 30, 0]]
cities = "ABCD"

best_cost, best_path = float("inf"), None
for p in permutations(range(1, len(dist))):
    path = (0,) + p + (0,)
    cost = sum(dist[a][b] for a, b in zip(path, path[1:]))
    if cost < best_cost:
        best_cost, best_path = cost, path

print("Shortest route:", " -> ".join(cities[i] for i in best_path))
print("Minimum cost:", best_cost)