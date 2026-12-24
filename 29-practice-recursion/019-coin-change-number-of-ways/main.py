from functools import lru_cache

def count_ways(coins, amount):
    @lru_cache(maxsize=None)
    def go(i, left):
        if left == 0:
            return 1
        if left < 0 or i == len(coins):
            return 0
        return go(i, left - coins[i]) + go(i + 1, left)
    return go(0, amount)

print(count_ways((1, 2, 5), 5), count_ways((2,), 3), count_ways((1, 5, 10, 25), 100))
