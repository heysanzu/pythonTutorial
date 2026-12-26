GRID = [
    "534678912", "672195348", "198342567",
    "859761423", "426853791", "713924856",
    "961537284", "287419635", "345286179",
]

def valid_group(cells):
    return sorted(cells) == list("123456789")

def valid_sudoku(grid):
    rows = list(grid)
    cols = ["".join(col) for col in zip(*grid)]
    boxes = ["".join(grid[r + i][c + j] for i in range(3) for j in range(3))
             for r in range(0, 9, 3) for c in range(0, 9, 3)]
    return all(valid_group(group) for group in rows + cols + boxes)

print(valid_sudoku(GRID))
broken = ["534678912"] + ["534678912"] + GRID[2:]
print(valid_sudoku(broken))
