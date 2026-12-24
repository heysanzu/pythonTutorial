table = [[9, 3, 7], [1, 8, 2], [6, 4, 5]]
flat = sorted(x for row in table for x in row)
print(flat)
