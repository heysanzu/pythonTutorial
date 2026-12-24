a, b = 0, 1
out = []
for _ in range(12):
    out.append(a)
    a, b = b, 2 * b + a
print(out)
