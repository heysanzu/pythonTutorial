point = (4, 7)
x, y = point
print(x, y)

first, *middle, last = (1, 2, 3, 4, 5)
print(first, middle, last)

def min_max(values):
    return min(values), max(values)

low, high = min_max([4, 9, 1])
print(low, high)

try:
    point[0] = 10
except TypeError as error:
    print("Error:", error)
