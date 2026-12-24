m = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
print("upper:", [[v if c >= r else 0 for c, v in enumerate(row)] for r, row in enumerate(m)])
print("lower:", [[v if c <= r else 0 for c, v in enumerate(row)] for r, row in enumerate(m)])
