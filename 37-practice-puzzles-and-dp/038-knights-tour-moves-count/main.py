def reachable(start, moves, size=8):
    frontier, seen = {start}, {start}
    for _ in range(moves):
        nxt = set()
        for r, c in frontier:
            for dr, dc in ((1, 2), (2, 1), (-1, 2), (-2, 1), (1, -2), (2, -1), (-1, -2), (-2, -1)):
                if 0 <= r + dr < size and 0 <= c + dc < size:
                    nxt.add((r + dr, c + dc))
        frontier = nxt - seen
        seen |= nxt
    return len(seen)

print([reachable((0, 0), k) for k in range(0, 7)])
