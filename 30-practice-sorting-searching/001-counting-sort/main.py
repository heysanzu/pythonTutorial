def counting_sort(nums):
    counts = [0] * (max(nums) + 1)
    for n in nums:
        counts[n] += 1
    return [value for value, c in enumerate(counts) for _ in range(c)]

print(counting_sort([4, 2, 2, 8, 3, 3, 1, 0, 8]))
