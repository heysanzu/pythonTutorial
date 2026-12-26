def is_symmetric(m):
    return m == [list(col) for col in zip(*m)]

print(is_symmetric([[1, 2, 3], [2, 4, 5], [3, 5, 6]]))
print(is_symmetric([[1, 2], [3, 4]]))
