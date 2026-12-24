def best_profit(prices):
    low, best = prices[0], 0
    for p in prices[1:]:
        best = max(best, p - low)
        low = min(low, p)
    return best

print(best_profit([7, 1, 5, 3, 6, 4]))
print(best_profit([7, 6, 4, 3, 1]))
