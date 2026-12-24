from functools import lru_cache

@lru_cache(maxsize=None)
def catalan(n):
    return 1 if n <= 1 else sum(catalan(i) * catalan(n - 1 - i) for i in range(n))

print([catalan(n) for n in range(12)])
