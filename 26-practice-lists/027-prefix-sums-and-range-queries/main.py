from itertools import accumulate

nums = [3, 1, 4, 1, 5, 9, 2, 6]
prefix = [0] + list(accumulate(nums))

def range_sum(left, right):
    return prefix[right + 1] - prefix[left]

print(prefix)
print(range_sum(0, 3), range_sum(2, 5), range_sum(4, 7))
