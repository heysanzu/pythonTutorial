def equilibrium(nums):
    total, left = sum(nums), 0
    for i, n in enumerate(nums):
        if left == total - left - n:
            return i
        left += n
    return -1

print(equilibrium([-7, 1, 5, 2, -4, 3, 0]))
print(equilibrium([1, 2, 3]))
