def pairs_with_difference(nums, k):
    seen = set(nums)
    return sorted((n, n + k) for n in seen if n + k in seen)

print(pairs_with_difference([1, 5, 3, 4, 2], 2))
print(pairs_with_difference([8, 12, 16, 4, 0, 20], 4))
