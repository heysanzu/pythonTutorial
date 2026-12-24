grid = [
    [1, 0, 0, 4],
    [0, 4, 1, 0],
    [0, 1, 4, 0],
    [4, 0, 0, 1],
]

def ok(r, c, v):
    if v in grid[r] or v in (grid[i][c] for i in range(4)):
        return False
    br, bc = r // 2 * 2, c // 2 * 2
    return all(grid[br + i][bc + j] != v for i in range(2) for j in range(2))

def solve():
    for r in range(4):
        for c in range(4):
            if grid[r][c] == 0:
                for v in range(1, 5):
                    if ok(r, c, v):
                        grid[r][c] = v
                        if solve():
                            return True
                        grid[r][c] = 0
                return False
    return True

solve()
for row in grid:
    print(row)
