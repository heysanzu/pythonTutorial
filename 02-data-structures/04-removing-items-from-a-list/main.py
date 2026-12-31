items = [5, 3, 8, 3, 9, 1]
items.remove(3)
print(items)
last = items.pop()
print(last, items)
second = items.pop(1)
print(second, items)
del items[0]
print(items)
items.clear()
print(items)

data = [1, 2, 3, 4, 5, 6]
data = [n for n in data if n % 2 == 1]
print(data)

try:
    [1, 2].remove(9)
except ValueError as error:
    print("ValueError:", error)
