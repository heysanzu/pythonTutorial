def max_profit(prices):
    hold, sold, rest = float("-inf"), 0, 0
    for p in prices:
        hold, sold, rest = max(hold, rest - p), hold + p, max(rest, sold)
    return max(sold, rest)

print(max_profit([1, 2, 3, 0, 2]), max_profit([1]), max_profit([6, 1, 3, 2, 4, 7]))
