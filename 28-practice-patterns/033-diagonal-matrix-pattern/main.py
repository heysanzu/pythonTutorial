n = 6
for r in range(n):
    print(" ".join("1" if r == c else "0" for c in range(n)))
