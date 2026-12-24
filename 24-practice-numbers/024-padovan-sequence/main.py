p = [1, 1, 1]
while len(p) < 15:
    p.append(p[-2] + p[-3])
print(p)
