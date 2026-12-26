from collections import deque

def safe(m, c):
    return 0 <= m <= 3 and 0 <= c <= 3 and (m == 0 or m >= c) and (3 - m == 0 or 3 - m >= 3 - c)

def solve():
    start = (3, 3, 1)
    queue, seen = deque([(start, [start])]), {start}
    while queue:
        (m, c, boat), path = queue.popleft()
        if (m, c) == (0, 0):
            return path
        for dm, dc in ((1, 0), (2, 0), (0, 1), (0, 2), (1, 1)):
            nm, nc = (m - dm, c - dc) if boat else (m + dm, c + dc)
            state = (nm, nc, 1 - boat)
            if safe(nm, nc) and state not in seen:
                seen.add(state)
                queue.append((state, path + [state]))

print(len(solve()) - 1, "crossings")
print(solve())
