nums = [5, 3, 8, 1]

nums.append(10)
nums.insert(0, 99)
nums.remove(3)
print(nums)

print(sorted(nums), nums)
nums.sort(reverse=True)
print(nums)

print(nums[1:3], nums[-1])
print(len(nums), max(nums), min(nums), sum(nums))

alias = nums
clone = nums.copy()
nums.append(0)
print(alias, clone)

matrix = [[1, 2, 3], [4, 5, 6]]
print(matrix[1][2])
