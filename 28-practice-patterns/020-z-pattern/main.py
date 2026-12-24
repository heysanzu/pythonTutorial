n = 7
for r in range(n):
    if r in (0, n - 1):
        print("*" * n)
    else:
        print(" " * (n - 1 - r) + "*")
