def step(grid):
    rows, cols = len(grid), len(grid[0])
    new = [[0] * cols for _ in range(rows)]
    for r in range(rows):
        for c in range(cols):
            n = sum(grid[(r + dr) % rows][(c + dc) % cols] for dr in (-1, 0, 1) for dc in (-1, 0, 1) if dr or dc)
            new[r][c] = 1 if n == 3 or (grid[r][c] and n == 2) else 0
    return new

grid = [[0] * 6 for _ in range(6)]
for r, c in ((1, 2), (2, 3), (3, 1), (3, 2), (3, 3)):
    grid[r][c] = 1
for _ in range(3):
    for row in grid:
        print("".join("#" if v else "." for v in row))
    print()
    grid = step(grid)
