def flood_fill(grid, r, c, new):
    old = grid[r][c]
    if old == new:
        return
    def fill(r, c):
        if 0 <= r < len(grid) and 0 <= c < len(grid[0]) and grid[r][c] == old:
            grid[r][c] = new
            for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                fill(r + dr, c + dc)
    fill(r, c)

grid = [[1, 1, 0, 0], [1, 0, 0, 1], [1, 1, 0, 1], [0, 0, 1, 1]]
flood_fill(grid, 0, 0, 7)
for row in grid:
    print(row)
