def fractional(items, capacity):
    total = 0.0
    for value, weight in sorted(items, key=lambda i: i[0] / i[1], reverse=True):
        take = min(weight, capacity)
        total += value * take / weight
        capacity -= take
        if not capacity:
            break
    return round(total, 2)

print(fractional([(60, 10), (100, 20), (120, 30)], 50))
