from math import prod

nums = [2, 3, 4, 5]
total = 1
for n in nums:
    total *= n
print(total, prod(nums))
