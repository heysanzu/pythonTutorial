def can_partition(nums):
    total = sum(nums)
    if total % 2:
        return False
    reachable = {0}
    for n in nums:
        reachable |= {r + n for r in reachable}
    return total // 2 in reachable

print(can_partition([1, 5, 11, 5]), can_partition([1, 2, 3, 5]))
