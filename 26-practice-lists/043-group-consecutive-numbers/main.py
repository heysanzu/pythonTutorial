def runs(nums):
    groups = [[nums[0]]]
    for n in nums[1:]:
        if n == groups[-1][-1] + 1:
            groups[-1].append(n)
        else:
            groups.append([n])
    return groups

print(runs([1, 2, 3, 7, 8, 10, 11, 12, 20]))
