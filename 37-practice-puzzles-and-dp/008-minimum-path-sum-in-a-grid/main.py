def min_path(grid):
    rows, cols = len(grid), len(grid[0])
    for r in range(rows):
        for c in range(cols):
            if r or c:
                up = grid[r - 1][c] if r else float("inf")
                left = grid[r][c - 1] if c else float("inf")
                grid[r][c] += min(up, left)
    return grid[-1][-1]

print(min_path([[1, 3, 1], [1, 5, 1], [4, 2, 1]]))
