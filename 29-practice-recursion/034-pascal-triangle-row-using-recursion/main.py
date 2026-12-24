def pascal_row(n):
    if n == 0:
        return [1]
    prev = pascal_row(n - 1)
    return [1] + [a + b for a, b in zip(prev, prev[1:])] + [1]

for n in range(7):
    print(pascal_row(n))
