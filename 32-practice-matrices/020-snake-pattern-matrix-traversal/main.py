m = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
print([v for i, row in enumerate(m) for v in (row if i % 2 == 0 else row[::-1])])
