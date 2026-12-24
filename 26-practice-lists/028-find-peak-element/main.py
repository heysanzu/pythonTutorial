def find_peak(nums):
    lo, hi = 0, len(nums) - 1
    while lo < hi:
        mid = (lo + hi) // 2
        if nums[mid] < nums[mid + 1]:
            lo = mid + 1
        else:
            hi = mid
    return lo

nums = [1, 3, 20, 4, 1, 0]
print(find_peak(nums), nums[find_peak(nums)])
