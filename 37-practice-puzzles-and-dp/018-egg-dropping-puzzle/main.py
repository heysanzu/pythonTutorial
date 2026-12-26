from functools import lru_cache

@lru_cache(maxsize=None)
def drops(eggs, floors):
    if floors <= 1 or eggs == 1:
        return floors
    return 1 + min(max(drops(eggs - 1, f - 1), drops(eggs, floors - f)) for f in range(1, floors + 1))

print(drops(1, 10), drops(2, 10), drops(2, 36), drops(3, 30))
