from collections import Counter

def count_pairs(nums, target):
    seen, pairs = Counter(), 0
    for n in nums:
        pairs += seen[target - n]
        seen[n] += 1
    return pairs

print(count_pairs([1, 5, 7, -1, 5], 6))
print(count_pairs([1, 1, 1, 1], 2))
