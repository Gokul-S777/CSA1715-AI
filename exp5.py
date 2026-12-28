from collections import deque

# state = (missionaries on left, cannibals on left, boat: 1 = left)
start, goal = (3, 3, 1), (0, 0, 0)

def valid(m, c):
    if not (0 <= m <= 3 and 0 <= c <= 3):
        return False
    if m > 0 and c > m:
        return False
    if 3 - m > 0 and 3 - c > 3 - m:
        return False
    return True

def solve():
    q = deque([(start, [start])])
    seen = {start}
    while q:
        (m, c, b), path = q.popleft()
        if (m, c, b) == goal:
            return path
        d = -1 if b else 1
        for dm, dc in ((1, 0), (2, 0), (0, 1), (0, 2), (1, 1)):
            n = (m + d*dm, c + d*dc, 1 - b)
            if valid(n[0], n[1]) and n not in seen:
                seen.add(n)
                q.append((n, path + [n]))
    return None

solution = solve()
if solution:
    print("Left(M,C)  Boat   Right(M,C)")
    for m, c, b in solution:
        print(f"({m},{c})      {'Left ' if b else 'Right'}  ({3-m},{3-c})")
else:
    print("No solution")
