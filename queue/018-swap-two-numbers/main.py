a, b = 10, 25
a, b = b, a
print(a, b)

x, y = 3, 8
temp = x
x = y
y = temp
print(x, y)

p, q = 6, 9
p = p + q
q = p - q
p = p - q
print(p, q)

items = ["a", "b", "c", "d"]
items[0], items[-1] = items[-1], items[0]
print(items)
