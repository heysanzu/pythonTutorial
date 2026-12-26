import math

def harmonic(n):
    return sum(1 / k for k in range(1, n + 1))

def leibniz(terms):
    return 4 * sum((-1) ** k / (2 * k + 1) for k in range(terms))

print(round(harmonic(10), 4), round(harmonic(1000), 4))
print(round(leibniz(1000), 5), round(leibniz(100000), 5), round(math.pi, 5))
