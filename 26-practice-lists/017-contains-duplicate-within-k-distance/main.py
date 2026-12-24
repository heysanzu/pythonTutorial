def near_duplicate(nums, k):
    last = {}
    for i, n in enumerate(nums):
        if n in last and i - last[n] <= k:
            return True
        last[n] = i
    return False

print(near_duplicate([1, 2, 3, 1], 3), near_duplicate([1, 0, 1, 1], 1), near_duplicate([1, 2, 3, 1, 2, 3], 2))
