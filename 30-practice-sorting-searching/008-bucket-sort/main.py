def bucket_sort(nums, buckets=5):
    low, high = min(nums), max(nums)
    size = (high - low) / buckets or 1
    groups = [[] for _ in range(buckets)]
    for n in nums:
        groups[min(int((n - low) / size), buckets - 1)].append(n)
    return [n for g in groups for n in sorted(g)]

print(bucket_sort([0.42, 0.32, 0.23, 0.52, 0.25, 0.47, 0.51]))
