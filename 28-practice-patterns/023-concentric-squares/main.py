n = 9
for r in range(n):
    print(" ".join(str(min(r, c, n - 1 - r, n - 1 - c) + 1) for c in range(n)))
