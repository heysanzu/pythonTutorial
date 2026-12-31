x, y = (4, 7)
print(x, y)
first, *rest = [1, 2, 3, 4]
print(first, rest)
head, *middle, tail = range(6)
print(head, middle, tail)

a, b = 1, 2
a, b = b, a
print(a, b)

name, _, city = ("Ana", 21, "Patna")
print(name, city)

for subject, mark in [("maths", 90), ("python", 95)]:
    print(subject, mark)

try:
    p, q = (1, 2, 3)
except ValueError as error:
    print("ValueError:", error)
