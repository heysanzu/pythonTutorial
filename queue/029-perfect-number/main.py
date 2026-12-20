def proper_divisor_sum(n):
    if n < 2:
        return 0
    total = 1
    for d in range(2, int(n ** 0.5) + 1):
        if n % d == 0:
            total += d
            if d != n // d:
                total += n // d
    return total

def is_perfect(n):
    return n > 1 and proper_divisor_sum(n) == n

print([n for n in range(1, 10000) if is_perfect(n)])
