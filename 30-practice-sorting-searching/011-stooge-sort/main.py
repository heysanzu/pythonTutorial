def stooge(items, lo=0, hi=None):
    hi = len(items) - 1 if hi is None else hi
    if items[lo] > items[hi]:
        items[lo], items[hi] = items[hi], items[lo]
    if hi - lo + 1 > 2:
        third = (hi - lo + 1) // 3
        stooge(items, lo, hi - third)
        stooge(items, lo + third, hi)
        stooge(items, lo, hi - third)
    return items

print(stooge([2, 4, 5, 3, 1]))
