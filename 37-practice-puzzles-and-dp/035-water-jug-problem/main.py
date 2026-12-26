from collections import deque

def water_jug(a, b, target):
    start, seen, queue = (0, 0), {(0, 0)}, deque([((0, 0), [])])
    while queue:
        (x, y), path = queue.popleft()
        if target in (x, y):
            return path + [(x, y)]
        pour_ab = min(x, b - y)
        pour_ba = min(y, a - x)
        for nxt in ((a, y), (x, b), (0, y), (x, 0), (x - pour_ab, y + pour_ab), (x + pour_ba, y - pour_ba)):
            if nxt not in seen:
                seen.add(nxt)
                queue.append((nxt, path + [(x, y)]))
    return None

print(water_jug(3, 5, 4))
