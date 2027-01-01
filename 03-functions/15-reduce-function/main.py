from functools import reduce

print(reduce(lambda a, b: a + b, [1, 2, 3, 4]))
print(reduce(lambda a, b: a * b, range(1, 6)))
print(reduce(max, [4, 9, 2, 7]))
print(reduce(lambda a, b: a + b, [], 0))
print(reduce(lambda acc, ch: acc + ch.upper(), "abc", ""))

steps = []
def trace(a, b):
    steps.append((a, b))
    return a + b

reduce(trace, [1, 2, 3, 4])
print(steps)
