def identity(n):
    return [[1 if r == c else 0 for c in range(n)] for r in range(n)]

for row in identity(4):
    print(row)
