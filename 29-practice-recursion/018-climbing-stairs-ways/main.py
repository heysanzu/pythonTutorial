from functools import lru_cache

@lru_cache(maxsize=None)
def ways(n):
    return 1 if n <= 1 else ways(n - 1) + ways(n - 2)

print([ways(n) for n in range(1, 13)])
