def subarray(nums, target):
    start, total = 0, 0
    for end, n in enumerate(nums):
        total += n
        while total > target and start <= end:
            total -= nums[start]
            start += 1
        if total == target:
            return nums[start:end + 1]
    return None

print(subarray([1, 4, 20, 3, 10, 5], 33))
print(subarray([1, 2, 3, 4], 100))
