def integrate(f, a, b, steps=1000):
    h = (b - a) / steps
    return h * (f(a) / 2 + sum(f(a + i * h) for i in range(1, steps)) + f(b) / 2)

print(round(integrate(lambda x: x ** 2, 0, 3), 4), "(exact 9)")
print(round(integrate(lambda x: 1 / x, 1, 10), 4), "(exact 2.3026)")
