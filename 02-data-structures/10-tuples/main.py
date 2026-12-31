point = (4, 7)
print(point[0], point[-1], len(point), point + (1,), point * 2)
print(type((5,)).__name__, type((5)).__name__)

try:
    point[0] = 9
except TypeError as error:
    print("TypeError:", error)

def min_max(values):
    return min(values), max(values)

print(min_max([3, 9, 1]))
locations = {(0, 0): "origin", (1, 2): "spot"}
print(locations[(1, 2)])
print(tuple([1, 2, 3]), (1, 2, 3).index(2), (1, 2, 2).count(2))
