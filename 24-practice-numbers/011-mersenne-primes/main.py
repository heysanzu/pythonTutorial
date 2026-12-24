def is_prime(n):
    if n < 2:
        return False
    for d in range(2, int(n ** 0.5) + 1):
        if n % d == 0:
            return False
    return True

for p in range(2, 20):
    if is_prime(2 ** p - 1):
        print(f"2^{p} - 1 = {2 ** p - 1}")
