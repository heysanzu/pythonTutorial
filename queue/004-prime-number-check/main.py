def is_prime(n):
    if n < 2:
        return False
    for divisor in range(2, int(n ** 0.5) + 1):
        if n % divisor == 0:
            return False
    return True

print([n for n in range(1, 50) if is_prime(n)])
print(is_prime(97), is_prime(91))
