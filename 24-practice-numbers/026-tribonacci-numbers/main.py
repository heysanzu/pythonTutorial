t = [0, 0, 1]
while len(t) < 14:
    t.append(sum(t[-3:]))
print(t)
