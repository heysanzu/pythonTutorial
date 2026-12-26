def primes_below(limit):
    flags = [True] * limit
    flags[0:2] = [False, False]
    for n in range(2, int(limit ** 0.5) + 1):
        if flags[n]:
            flags[n * n::n] = [False] * len(flags[n * n::n])
    return [n for n, ok in enumerate(flags) if ok]

primes = primes_below(10000)
gap, start = max((q - p, p) for p, q in zip(primes, primes[1:]))
print(f"largest gap below 10000: {gap} after {start}")
