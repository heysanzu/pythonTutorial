from math import isqrt

def is_square(x):
    return isqrt(x) ** 2 == x

def is_fibonacci(n):
    return is_square(5 * n * n + 4) or is_square(5 * n * n - 4)

print([n for n in range(0, 100) if is_fibonacci(n)])
