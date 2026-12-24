n = 7
for r in range(n):
    print("".join("*" if c in (0, n - 1) or c == r else " " for c in range(n)).rstrip())
