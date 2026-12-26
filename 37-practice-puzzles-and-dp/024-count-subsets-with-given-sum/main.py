def count_subsets(nums, target):
    ways = [1] + [0] * target
    for n in nums:
        for s in range(target, n - 1, -1):
            ways[s] += ways[s - n]
    return ways[target]

print(count_subsets([2, 3, 5, 6, 8, 10], 10), count_subsets([1, 1, 1, 1], 2))
