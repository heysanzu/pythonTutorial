m = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
groups = {}
for r in range(3):
    for c in range(3):
        groups.setdefault(r + c, []).append(m[r][c])
print(list(groups.values()))
