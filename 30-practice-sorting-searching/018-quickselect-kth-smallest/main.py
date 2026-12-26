def quickselect(items, k):
    pivot = items[len(items) // 2]
    smaller = [x for x in items if x < pivot]
    equal = [x for x in items if x == pivot]
    larger = [x for x in items if x > pivot]
    if k < len(smaller):
        return quickselect(smaller, k)
    if k < len(smaller) + len(equal):
        return pivot
    return quickselect(larger, k - len(smaller) - len(equal))

data = [7, 10, 4, 3, 20, 15]
print([quickselect(data, k) for k in range(len(data))])
