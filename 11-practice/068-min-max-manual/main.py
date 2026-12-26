def min_max(values):
    smallest = largest = values[0]
    for v in values[1:]:
        if v < smallest:
            smallest = v
        elif v > largest:
            largest = v
    return smallest, largest

print(min_max([7, 2, 9, -4, 15, 0]))
print(min_max([5]))
