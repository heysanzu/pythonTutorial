def newton(f, df, x, steps=8):
    for _ in range(steps):
        x -= f(x) / df(x)
    return x

print(newton(lambda x: x * x - 2, lambda x: 2 * x, 1))
print(newton(lambda x: x ** 3 - x - 2, lambda x: 3 * x * x - 1, 1.5))
