def gnome_sort(items):
    items, i = items[:], 0
    while i < len(items):
        if i == 0 or items[i - 1] <= items[i]:
            i += 1
        else:
            items[i - 1], items[i] = items[i], items[i - 1]
            i -= 1
    return items

print(gnome_sort([34, 2, 10, -9, 7, 7]))
