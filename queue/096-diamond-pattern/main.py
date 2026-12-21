def diamond(n):
    rows = list(range(1, 2 * n, 2)) + list(range(2 * n - 3, 0, -2))
    width = 2 * n - 1
    return "\n".join(("*" * stars).center(width).rstrip() for stars in rows)

print(diamond(5))
