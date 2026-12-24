def ap(a, d, n):
    nth = a + (n - 1) * d
    total = n * (2 * a + (n - 1) * d) // 2
    return nth, total

for a, d, n in ((2, 3, 10), (5, 5, 20), (100, -7, 8)):
    print(f"a={a}, d={d}, n={n} -> nth={ap(a, d, n)[0]}, sum={ap(a, d, n)[1]}")
