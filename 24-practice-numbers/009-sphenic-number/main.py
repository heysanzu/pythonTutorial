def prime_factors(n):
    factors, d = [], 2
    while d * d <= n:
        while n % d == 0:
            factors.append(d)
            n //= d
        d += 1
    if n > 1:
        factors.append(n)
    return factors

def is_sphenic(n):
    f = prime_factors(n)
    return len(f) == 3 and len(set(f)) == 3

print([n for n in range(1, 200) if is_sphenic(n)])
