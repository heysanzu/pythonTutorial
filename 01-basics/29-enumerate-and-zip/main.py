fruits = ["apple", "banana", "mango"]
for index, fruit in enumerate(fruits, start=1):
    print(index, fruit)

names = ["Ana", "Raj", "Lee"]
marks = [88, 72, 95]
for name, mark in zip(names, marks):
    print(f"{name}: {mark}")

for i, (name, mark) in enumerate(zip(names, marks)):
    print(i, name, mark)

print(dict(zip(names, marks)))
print(list(zip("abc", [1, 2])))
