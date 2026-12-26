cache = {1: 1}

def chain(n):
    if n not in cache:
        cache[n] = 1 + chain(n // 2 if n % 2 == 0 else 3 * n + 1)
    return cache[n]

best = max(range(1, 100000), key=chain)
print(best, chain(best))
