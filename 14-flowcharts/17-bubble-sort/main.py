def bubble_sort(items):
    items = items[:]
    n = len(items)
    for p in range(n - 1):
        for j in range(n - p - 1):
            if items[j] > items[j + 1]:
                items[j], items[j + 1] = items[j + 1], items[j]
    return items

print(bubble_sort([64, 34, 25, 12, 22, 11, 90]))
