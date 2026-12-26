import cmath

def solve(a, b, c):
    discriminant = b * b - 4 * a * c
    root = cmath.sqrt(discriminant)
    return (-b + root) / (2 * a), (-b - root) / (2 * a)

for coefficients in ((1, -3, 2), (1, 2, 1), (1, 2, 5)):
    r1, r2 = solve(*coefficients)
    print(coefficients, "->", r1, r2)
