def count_prime_factors(n):
    count, d = 0, 2
    while d * d <= n:
        while n % d == 0:
            count += 1
            n //= d
        d += 1
    return count + (1 if n > 1 else 0)

print([n for n in range(2, 60) if count_prime_factors(n) == 2])
