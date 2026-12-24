from functools import lru_cache

calls = 0

def slow(n):
    global calls
    calls += 1
    return n if n < 2 else slow(n - 1) + slow(n - 2)

@lru_cache(maxsize=None)
def fast(n):
    return n if n < 2 else fast(n - 1) + fast(n - 2)

print(slow(20), "calls without cache:", calls)
print(fast(20), "cache info:", fast.cache_info().misses, "computations")
