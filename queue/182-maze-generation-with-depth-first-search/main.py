import random

random.seed(8)
w, h = 8, 5
grid = [["#"] * (2 * w + 1) for _ in range(2 * h + 1)]

def carve(x, y):
    grid[2 * y + 1][2 * x + 1] = " "
    dirs = [(1, 0), (-1, 0), (0, 1), (0, -1)]
    random.shuffle(dirs)
    for dx, dy in dirs:
        nx, ny = x + dx, y + dy
        if 0 <= nx < w and 0 <= ny < h and grid[2 * ny + 1][2 * nx + 1] == "#":
            grid[2 * y + 1 + dy][2 * x + 1 + dx] = " "
            carve(nx, ny)

carve(0, 0)
for row in grid:
    print("".join(row))
