x = [1, 2, 3, 4, 5]
y = [2.2, 4.1, 6.2, 7.9, 10.1]
n = len(x)
m = (n * sum(a * b for a, b in zip(x, y)) - sum(x) * sum(y)) / (n * sum(a * a for a in x) - sum(x) ** 2)
b = (sum(y) - m * sum(x)) / n
print(f"y = {m:.3f}x + {b:.3f}")
print("prediction at x=6:", round(m * 6 + b, 2))
