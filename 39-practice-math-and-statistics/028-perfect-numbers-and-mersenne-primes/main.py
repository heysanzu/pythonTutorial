def is_prime(n):
    return n > 1 and all(n % d for d in range(2, int(n ** 0.5) + 1))

for p in range(2, 14):
    m = 2 ** p - 1
    if is_prime(m):
        print(p, 2 ** (p - 1) * m)
