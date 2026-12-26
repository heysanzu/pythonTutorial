import math

def count_primes(n):
    flags = bytearray([1]) * (n + 1)
    flags[:2] = b"\x00\x00"
    for i in range(2, int(n ** 0.5) + 1):
        if flags[i]:
            flags[i * i::i] = bytearray(len(flags[i * i::i]))
    return sum(flags)

for n in (100, 1000, 10000, 100000):
    print(n, count_primes(n), round(n / math.log(n)))
