import math

def jump_search(items, target):
    step = int(math.sqrt(len(items)))
    prev = 0
    while prev < len(items) and items[min(prev + step, len(items)) - 1] < target:
        prev += step
    for i in range(prev, min(prev + step, len(items))):
        if items[i] == target:
            return i
    return -1

data = list(range(0, 100, 5))
print(jump_search(data, 55), jump_search(data, 56))
