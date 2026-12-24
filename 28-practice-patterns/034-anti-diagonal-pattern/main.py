n = 6
for r in range(n):
    print(" ".join("1" if r + c == n - 1 else "0" for c in range(n)))
