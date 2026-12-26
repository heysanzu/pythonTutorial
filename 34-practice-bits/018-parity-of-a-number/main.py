def parity(n):
    p = 0
    while n:
        p ^= n & 1
        n >>= 1
    return p

print([(n, parity(n)) for n in range(10)])
