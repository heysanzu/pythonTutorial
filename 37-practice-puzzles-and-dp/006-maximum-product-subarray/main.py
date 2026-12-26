def max_product(nums):
    best = hi = lo = nums[0]
    for n in nums[1:]:
        candidates = (n, hi * n, lo * n)
        hi, lo = max(candidates), min(candidates)
        best = max(best, hi)
    return best

print(max_product([2, 3, -2, 4]), max_product([-2, 0, -1]), max_product([-2, 3, -4]))
