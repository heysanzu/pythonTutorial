from collections import Counter

def prime_factors(n):
    factors, divisor = [], 2
    while divisor * divisor <= n:
        while n % divisor == 0:
            factors.append(divisor)
            n //= divisor
        divisor += 1
    if n > 1:
        factors.append(n)
    return factors

for n in (360, 97, 1001, 2 ** 10):
    factors = prime_factors(n)
    print(n, factors, dict(Counter(factors)))
