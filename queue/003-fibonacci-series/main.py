def fibonacci(count):
    a, b = 0, 1
    series = []
    for _ in range(count):
        series.append(a)
        a, b = b, a + b
    return series

print(fibonacci(12))
