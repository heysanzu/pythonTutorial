rows = 7
for i in range(1, rows + 1):
    print(" " * (rows - i) * 2 + " ".join(str(k) for k in range(1, i + 1)))
