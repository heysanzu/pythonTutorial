from functools import lru_cache
from math import comb

@lru_cache(maxsize=None)
def choose(n, k):
    if k in (0, n):
        return 1
    return choose(n - 1, k - 1) + choose(n - 1, k)

print(choose(5, 2), choose(10, 3), choose(30, 15) == comb(30, 15))
