from collections import deque

def rotate_right(items, k):
    if not items:
        return items
    k %= len(items)
    return items[-k:] + items[:-k]

print(rotate_right([1, 2, 3, 4, 5], 2))
print(rotate_right([1, 2, 3, 4, 5], 7))
print(rotate_right([1, 2, 3, 4, 5], -1))

d = deque([1, 2, 3, 4, 5])
d.rotate(2)
print(list(d))
