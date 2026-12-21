def fibonacci(n):
    a, b = 0, 1
    count = 0
    series = []
    while count < n:
        series.append(a)
        next_value = a + b
        a, b = b, next_value
        count += 1
    return series

print(fibonacci(10))
