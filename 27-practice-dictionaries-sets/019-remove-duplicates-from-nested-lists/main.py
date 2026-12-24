data = [[1, 2], [3, 4], [1, 2], [5], [3, 4]]
print([list(t) for t in dict.fromkeys(tuple(x) for x in data)])
