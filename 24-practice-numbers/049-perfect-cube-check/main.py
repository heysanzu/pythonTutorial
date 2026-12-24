def is_cube(n):
    root = round(abs(n) ** (1 / 3))
    return root ** 3 == abs(n)

print([n for n in range(1, 400) if is_cube(n)])
