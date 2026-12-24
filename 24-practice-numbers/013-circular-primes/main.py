def is_prime(n):
    if n < 2:
        return False
    return all(n % d for d in range(2, int(n ** 0.5) + 1))

def is_circular(n):
    s = str(n)
    return all(is_prime(int(s[i:] + s[:i])) for i in range(len(s)))

print([n for n in range(2, 1000) if is_circular(n)])
