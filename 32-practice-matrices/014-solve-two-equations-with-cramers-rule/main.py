def solve(a, b, c, d, e, f):
    det = a * d - b * c
    if det == 0:
        return None
    return (e * d - b * f) / det, (a * f - e * c) / det

print(solve(2, 1, 1, 3, 5, 10))
print(solve(1, 2, 2, 4, 3, 6))
