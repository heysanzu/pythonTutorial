def split_point(nums):
    left = 0
    total = sum(nums)
    for i, n in enumerate(nums):
        left += n
        if left == total - left:
            return i + 1
    return -1

print(split_point([1, 2, 3, 3, 2, 1]))
print(split_point([1, 2, 3]))
