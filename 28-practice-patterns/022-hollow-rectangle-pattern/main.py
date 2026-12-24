rows, cols = 5, 12
for r in range(rows):
    if r in (0, rows - 1):
        print("*" * cols)
    else:
        print("*" + " " * (cols - 2) + "*")
