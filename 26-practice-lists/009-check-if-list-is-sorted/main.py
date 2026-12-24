def order(nums):
    if all(a <= b for a, b in zip(nums, nums[1:])):
        return "ascending"
    if all(a >= b for a, b in zip(nums, nums[1:])):
        return "descending"
    return "unsorted"

for nums in ([1, 2, 2, 5], [9, 7, 7, 1], [3, 1, 2], [4]):
    print(nums, order(nums))
