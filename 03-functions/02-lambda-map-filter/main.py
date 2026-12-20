from functools import reduce

nums = [1, 2, 3, 4, 5, 6]

print(list(map(lambda n: n * 2, nums)))
print(list(filter(lambda n: n % 2 == 0, nums)))
print(reduce(lambda a, b: a * b, nums))

people = [("Ana", 30), ("Raj", 22), ("Lee", 27)]
print(sorted(people, key=lambda p: p[1]))
print(max(people, key=lambda p: p[1]))
