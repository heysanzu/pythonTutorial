def is_prime(n):
    return n > 1 and all(n % d for d in range(2, int(n ** 0.5) + 1))

for n in range(4, 41, 2):
    p = next(p for p in range(2, n) if is_prime(p) and is_prime(n - p))
    print(f"{n} = {p} + {n - p}")
