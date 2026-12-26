def pancake_sort(items):
    items = items[:]
    for size in range(len(items), 1, -1):
        biggest = items.index(max(items[:size]))
        if biggest != size - 1:
            items[:biggest + 1] = reversed(items[:biggest + 1])
            items[:size] = reversed(items[:size])
    return items

print(pancake_sort([23, 10, 20, 11, 12, 6, 7]))
