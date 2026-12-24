n = 7
mid = n // 2
for r in range(n):
    print("".join("*" if r == mid or c == mid else " " for c in range(n)).rstrip())
