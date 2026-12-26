def rob(houses):
    take = skip = 0
    for h in houses:
        take, skip = skip + h, max(take, skip)
    return max(take, skip)

print(rob([2, 7, 9, 3, 1]), rob([1, 2, 3, 1]), rob([5]))
