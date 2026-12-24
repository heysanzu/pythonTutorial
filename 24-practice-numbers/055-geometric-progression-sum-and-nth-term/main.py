def gp(a, r, n):
    nth = a * r ** (n - 1)
    total = n * a if r == 1 else a * (r ** n - 1) / (r - 1)
    return nth, total

for a, r, n in ((1, 2, 10), (3, 3, 5), (100, 0.5, 6)):
    print(f"a={a}, r={r}, n={n} -> nth={gp(a, r, n)[0]}, sum={gp(a, r, n)[1]}")
