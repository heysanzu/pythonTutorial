def is_hamming(n):
    for p in (2, 3, 5):
        while n % p == 0:
            n //= p
    return n == 1

print([n for n in range(1, 60) if is_hamming(n)])
