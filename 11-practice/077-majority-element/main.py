def majority(nums):
    candidate, count = None, 0
    for n in nums:
        if count == 0:
            candidate = n
        count += 1 if n == candidate else -1
    return candidate if nums.count(candidate) > len(nums) // 2 else None

print(majority([2, 2, 1, 1, 1, 2, 2]))
print(majority([1, 2, 3]))
