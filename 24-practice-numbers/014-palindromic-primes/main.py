def is_prime(n):
    if n < 2:
        return False
    return all(n % d for d in range(2, int(n ** 0.5) + 1))

print([n for n in range(2, 1000) if is_prime(n) and str(n) == str(n)[::-1]])
