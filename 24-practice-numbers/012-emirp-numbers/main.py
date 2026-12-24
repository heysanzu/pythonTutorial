def is_prime(n):
    if n < 2:
        return False
    return all(n % d for d in range(2, int(n ** 0.5) + 1))

def is_emirp(n):
    r = int(str(n)[::-1])
    return n != r and is_prime(n) and is_prime(r)

print([n for n in range(2, 400) if is_emirp(n)])
