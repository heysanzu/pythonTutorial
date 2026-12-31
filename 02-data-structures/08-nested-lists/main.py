grid = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
print(grid[1][2], grid[0], len(grid), len(grid[0]))

for row in grid:
    print(row, sum(row))

print([row[1] for row in grid])
print([x for row in grid for x in row])

wrong = [[0] * 3] * 3
wrong[0][0] = 1
print("wrong:", wrong)
right = [[0] * 3 for _ in range(3)]
right[0][0] = 1
print("right:", right)
