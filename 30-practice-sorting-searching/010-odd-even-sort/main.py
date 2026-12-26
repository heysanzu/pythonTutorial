def odd_even_sort(items):
    items, done = items[:], False
    while not done:
        done = True
        for start in (1, 0):
            for i in range(start, len(items) - 1, 2):
                if items[i] > items[i + 1]:
                    items[i], items[i + 1] = items[i + 1], items[i]
                    done = False
    return items

print(odd_even_sort([34, 2, 10, -9, 7, 3, 18]))
