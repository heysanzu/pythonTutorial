nums = [1, 2, 3, 4]
print(list(map(lambda n: n * 2, nums)))
print(list(map(str, nums)))
print(list(map(str.upper, ["a", "b", "c"])))
print(list(map(len, ["apple", "kiwi", "fig"])))
print(list(map(lambda a, b: a + b, [1, 2, 3], [10, 20, 30])))
print([n * 2 for n in nums])

result = map(abs, [-1, -2, 3])
print(result.__class__.__name__, list(result))
