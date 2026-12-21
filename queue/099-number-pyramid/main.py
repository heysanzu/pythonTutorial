rows = 6
width = 2 * rows - 1

for i in range(1, rows + 1):
    up = list(range(1, i + 1))
    down = list(range(i - 1, 0, -1))
    print(" ".join(str(n) for n in up + down).center(width * 2 - 1))
