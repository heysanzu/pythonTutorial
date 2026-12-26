from functools import reduce

print(reduce(lambda a, b: a * b, range(1, 8)))
print(reduce(lambda a, b: a + [b] if b not in a else a, [1, 2, 2, 3, 1], []))
print(reduce(max, [4, 9, 2, 7]))
