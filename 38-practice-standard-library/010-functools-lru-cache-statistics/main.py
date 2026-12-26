from functools import lru_cache

@lru_cache(maxsize=32)
def square(n):
    return n * n

for n in (1, 2, 3, 2, 1, 4, 2):
    square(n)
print(square.cache_info())
