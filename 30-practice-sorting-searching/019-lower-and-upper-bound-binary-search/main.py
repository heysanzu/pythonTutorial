def lower_bound(items, x):
    lo, hi = 0, len(items)
    while lo < hi:
        mid = (lo + hi) // 2
        if items[mid] < x:
            lo = mid + 1
        else:
            hi = mid
    return lo

def upper_bound(items, x):
    lo, hi = 0, len(items)
    while lo < hi:
        mid = (lo + hi) // 2
        if items[mid] <= x:
            lo = mid + 1
        else:
            hi = mid
    return lo

data = [1, 2, 4, 4, 4, 7, 9]
print(lower_bound(data, 4), upper_bound(data, 4), upper_bound(data, 4) - lower_bound(data, 4), "copies")
