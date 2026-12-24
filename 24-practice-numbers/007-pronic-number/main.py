from math import isqrt

def is_pronic(n):
    k = isqrt(n)
    return k * (k + 1) == n

print([n for n in range(0, 150) if is_pronic(n)])
