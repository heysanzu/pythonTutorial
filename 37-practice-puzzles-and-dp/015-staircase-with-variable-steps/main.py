def ways(n, steps):
    w = [1] + [0] * n
    for i in range(1, n + 1):
        w[i] = sum(w[i - s] for s in steps if i >= s)
    return w[n]

print(ways(10, (1, 2)), ways(10, (1, 2, 3)), ways(10, (2, 5)))
