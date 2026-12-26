def ternary_max(f, lo, hi, steps=100):
    for _ in range(steps):
        a, b = lo + (hi - lo) / 3, hi - (hi - lo) / 3
        if f(a) < f(b):
            lo = a
        else:
            hi = b
    return (lo + hi) / 2

x = ternary_max(lambda x: -(x - 3) ** 2 + 9, 0, 10)
print(round(x, 4))
