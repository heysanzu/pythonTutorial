def rotate_left(items, k):
    k %= len(items)
    return items[k:] + items[:k]

print(rotate_left([1, 2, 3, 4, 5], 2))
print(rotate_left([1, 2, 3, 4, 5], 7))
