def selection_sort(items):
    items = items[:]
    for start in range(len(items) - 1):
        smallest = min(range(start, len(items)), key=items.__getitem__)
        items[start], items[smallest] = items[smallest], items[start]
    return items

print(selection_sort([29, 10, 14, 37, 13, 5]))
print(selection_sort(list("python")))
