def total(nums):
    return 0 if not nums else nums[0] + total(nums[1:])

def largest(nums):
    return nums[0] if len(nums) == 1 else max(nums[0], largest(nums[1:]))

data = [4, 9, 2, 7, 5]
print(total(data), largest(data))
