def divisor_sum(n):
    total = 0
    for d in range(1, int(n ** 0.5) + 1):
        if n % d == 0:
            total += d
            if d != n // d:
                total += n // d
    return total

for n in (6, 12, 28, 100):
    print(n, divisor_sum(n))
