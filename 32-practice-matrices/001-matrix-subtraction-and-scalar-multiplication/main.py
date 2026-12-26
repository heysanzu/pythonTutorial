a = [[5, 7, 9], [1, 2, 3]]
b = [[1, 2, 3], [4, 5, 6]]
print([[x - y for x, y in zip(r1, r2)] for r1, r2 in zip(a, b)])
print([[3 * x for x in row] for row in a])
