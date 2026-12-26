import bisect

def exponential_search(items, target):
    bound = 1
    while bound < len(items) and items[bound] < target:
        bound *= 2
    lo, hi = bound // 2, min(bound + 1, len(items))
    i = bisect.bisect_left(items, target, lo, hi)
    return i if i < len(items) and items[i] == target else -1

data = list(range(3, 300, 3))
print(exponential_search(data, 150), exponential_search(data, 151))
