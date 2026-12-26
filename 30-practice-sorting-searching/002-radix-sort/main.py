def radix_sort(nums):
    place = 1
    while place <= max(nums):
        buckets = [[] for _ in range(10)]
        for n in nums:
            buckets[n // place % 10].append(n)
        nums = [n for bucket in buckets for n in bucket]
        place *= 10
    return nums

print(radix_sort([170, 45, 75, 90, 802, 24, 2, 66]))
