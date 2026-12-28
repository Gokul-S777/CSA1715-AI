from collections import deque

A, B, target = 4, 3, 2

def solve():
    q = deque([((0, 0), [((0, 0), "Start")])])
    seen = {(0, 0)}
    while q:
        (x, y), path = q.popleft()
        if x == target or y == target:
            return path
        t1 = min(x, B - y)  # pour A -> B
        t2 = min(y, A - x)  # pour B -> A
        moves = [((A, y), "Fill A"), ((x, B), "Fill B"),
                 ((0, y), "Empty A"), ((x, 0), "Empty B"),
                 ((x - t1, y + t1), "Pour A to B"),
                 ((x + t2, y - t2), "Pour B to A")]
        for state, action in moves:
            if state not in seen:
                seen.add(state)
                q.append((state, path + [(state, action)]))
    return None

solution = solve()
if solution:
    for (x, y), action in solution:
        print(f"{action:12} -> Jug A = {x}, Jug B = {y}")
else:
    print("No solution")
