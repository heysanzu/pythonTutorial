def inversions(nums):
    return sum(1 for i in range(len(nums)) for j in range(i + 1, len(nums)) if nums[i] > nums[j])

print(inversions([2, 4, 1, 3, 5]))
print(inversions([5, 4, 3, 2, 1]))
print(inversions([1, 2, 3]))
