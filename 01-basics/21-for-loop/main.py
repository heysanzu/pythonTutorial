for fruit in ["apple", "banana", "mango"]:
    print(fruit)

for ch in "Python":
    print(ch, end=" ")
print()

total = 0
for n in [4, 8, 15, 16, 23, 42]:
    total += n
print("total:", total)

for key, value in {"a": 1, "b": 2}.items():
    print(key, "=", value)

for row in [[1, 2], [3, 4]]:
    print(row, "sum", sum(row))
