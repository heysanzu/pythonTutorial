import math

def volume_of_an_ellipsoid(a, b, c):
    return 4 / 3 * math.pi * a * b * c

for a, b, c in [(1, 2, 3), (5, 5, 5), (2, 3, 4)]:
    print(f"a={a}, b={b}, c={c} -> {volume_of_an_ellipsoid(a, b, c):.2f}")
