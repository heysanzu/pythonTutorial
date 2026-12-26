def paths(grid):
    rows, cols = len(grid), len(grid[0])
    dp = [[0] * cols for _ in range(rows)]
    dp[0][0] = 1 - grid[0][0]
    for r in range(rows):
        for c in range(cols):
            if grid[r][c]:
                dp[r][c] = 0
            elif r or c:
                dp[r][c] = (dp[r - 1][c] if r else 0) + (dp[r][c - 1] if c else 0)
    return dp[-1][-1]

print(paths([[0, 0, 0], [0, 1, 0], [0, 0, 0]]), paths([[0, 1], [0, 0]]))
