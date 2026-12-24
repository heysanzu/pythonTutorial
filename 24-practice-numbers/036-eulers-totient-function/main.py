from math import gcd

def phi(n):
    return sum(1 for k in range(1, n + 1) if gcd(n, k) == 1)

print([(n, phi(n)) for n in range(1, 16)])
