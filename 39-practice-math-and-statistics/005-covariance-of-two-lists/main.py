x = [2, 4, 6, 8]
y = [1, 3, 5, 9]
mx, my = sum(x) / len(x), sum(y) / len(y)
print(sum((a - mx) * (b - my) for a, b in zip(x, y)) / len(x))
