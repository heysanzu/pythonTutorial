m = [[0, 3, 0], [4, 0, 0], [0, 0, 7]]
zeros = sum(row.count(0) for row in m)
print(zeros, f"{zeros / 9:.0%} of the cells are zero")
