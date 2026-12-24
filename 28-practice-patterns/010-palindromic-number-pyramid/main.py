rows = 6
for i in range(1, rows + 1):
    nums = list(range(1, i + 1)) + list(range(i - 1, 0, -1))
    print(" " * (rows - i) * 2 + " ".join(map(str, nums)))
