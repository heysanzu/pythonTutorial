n = 9
for r in range(n):
    print("".join("X" if c in (r, n - 1 - r) else "." for c in range(n)))
