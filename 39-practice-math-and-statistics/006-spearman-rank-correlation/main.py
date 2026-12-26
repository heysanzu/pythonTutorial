def ranks(data):
    order = sorted(range(len(data)), key=lambda i: data[i])
    r = [0] * len(data)
    for rank, i in enumerate(order, start=1):
        r[i] = rank
    return r

x = [86, 97, 99, 100, 101, 103, 106, 110, 112, 113]
y = [2, 20, 28, 27, 50, 29, 7, 17, 6, 12]
rx, ry = ranks(x), ranks(y)
n = len(x)
d2 = sum((a - b) ** 2 for a, b in zip(rx, ry))
print(round(1 - 6 * d2 / (n * (n * n - 1)), 4))
