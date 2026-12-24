def two_sum(numbers, target):
    seen = {}
    for index, n in enumerate(numbers):
        partner = target - n
        if partner in seen:
            return seen[partner], index
        seen[n] = index
    return None

print(two_sum([2, 7, 11, 15], 9))
print(two_sum([3, 2, 4], 6))
print(two_sum([1, 2, 3], 100))
