m = [[3, 1, 4], [1, 5, 9], [2, 6, 5]]
print("rows:   ", [sum(r) for r in m])
print("columns:", [sum(c) for c in zip(*m)])
