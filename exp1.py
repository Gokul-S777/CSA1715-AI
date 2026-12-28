import heapq

goal = "123456780"

def neighbors(s):
    i = s.index("0")
    r, c = divmod(i, 3)
    for dr, dc in ((-1, 0), (1, 0), (0, -1), (0, 1)):
        x, y = r + dr, c + dc
        if 0 <= x < 3 and 0 <= y < 3:
            t = list(s)
            t[i], t[x*3+y] = t[x*3+y], t[i]
            yield "".join(t)

def h(s):  # Manhattan distance
    return sum(abs(i//3 - (int(v)-1)//3) + abs(i % 3 - (int(v)-1) % 3)
               for i, v in enumerate(s) if v != "0")

def solve(start):
    pq = [(h(start), 0, start, [start])]
    seen = set()
    while pq:
        _, g, s, path = heapq.heappop(pq)
        if s == goal:
            return path
        if s in seen:
            continue
        seen.add(s)
        for n in neighbors(s):
            if n not in seen:
                heapq.heappush(pq, (g+1+h(n), g+1, n, path+[n]))

path = solve("123405786")
if path:
    for step, s in enumerate(path):
        print("Step", step)
        for i in range(0, 9, 3):
            print(*s[i:i+3])
    print("Total moves:", len(path) - 1)
else:
    print("No solution")

