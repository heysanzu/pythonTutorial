import math

def is_perfect_square(n):
    return n >= 0 and math.isqrt(n) ** 2 == n

for n in (0, 1, 16, 26, 144, 10 ** 12, 10 ** 12 + 1):
    print(n, is_perfect_square(n))
