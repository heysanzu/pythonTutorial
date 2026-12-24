d = [1, 0]
for n in range(2, 11):
    d.append((n - 1) * (d[-1] + d[-2]))
print(d)
