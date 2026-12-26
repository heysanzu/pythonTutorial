def rod_cutting(prices, n):
    best = [0] * (n + 1)
    for length in range(1, n + 1):
        best[length] = max(prices[i - 1] + best[length - i] for i in range(1, min(length, len(prices)) + 1))
    return best[n]

prices = [1, 5, 8, 9, 10, 17, 17, 20]
print(rod_cutting(prices, 4), rod_cutting(prices, 8))
