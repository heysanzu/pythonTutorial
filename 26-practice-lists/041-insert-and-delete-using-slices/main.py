nums = [1, 2, 3, 4, 5]
nums[1:3] = [20, 30, 40]
print(nums)
nums[::2] = [0, 0, 0]
print(nums)
del nums[1:3]
print(nums)
