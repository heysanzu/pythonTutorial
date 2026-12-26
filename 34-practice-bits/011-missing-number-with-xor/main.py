def missing(nums):
    result = len(nums)
    for i, n in enumerate(nums):
        result ^= i ^ n
    return result

print(missing([3, 0, 1]), missing([9, 6, 4, 2, 3, 5, 7, 0, 1]))
