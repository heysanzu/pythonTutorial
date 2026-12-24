def is_sorted(items):
    return len(items) < 2 or (items[0] <= items[1] and is_sorted(items[1:]))

for data in ([1, 2, 3, 5], [3, 1, 2], []):
    print(data, is_sorted(data))
