nums = [10, 20, 30, 40, 50, 60, 70]
print(nums[0], nums[-1], nums[-2])
print(nums[1:4], nums[:3], nums[4:])
print(nums[::2], nums[1::2])
print(nums[::-1])
print(nums[5:2:-1])
print(nums[10:], nums[-3:])

try:
    print(nums[10])
except IndexError as error:
    print("IndexError:", error)
