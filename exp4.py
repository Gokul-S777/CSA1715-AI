from itertools import permutations

# SEND + MORE = MONEY
letters = "SENDMORY"

def value(word, m):
    return int("".join(str(m[c]) for c in word))

for p in permutations(range(10), len(letters)):
    m = dict(zip(letters, p))
    if m["S"] == 0 or m["M"] == 0:
        continue
    if value("SEND", m) + value("MORE", m) == value("MONEY", m):
        print("SEND  =", value("SEND", m))
        print("MORE  =", value("MORE", m))
        print("MONEY =", value("MONEY", m))
        print(m)
        break