def count_primes(n):
    flags = bytearray([1]) * n
    flags[:2] = b"\x00\x00"
    for i in range(2, int(n ** 0.5) + 1):
        if flags[i]:
            flags[i * i::i] = bytearray(len(flags[i * i::i]))
    return sum(flags)

for n in (10, 100, 1000, 100000):
    print(n, count_primes(n))
