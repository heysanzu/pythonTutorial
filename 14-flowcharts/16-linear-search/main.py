def linear_search(items, target):
    i = 0
    while i < len(items):
        if items[i] == target:
            return i
        i += 1
    return -1

data = [9, 4, 7, 1, 8]
print(linear_search(data, 7), linear_search(data, 100))
