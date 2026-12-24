def d(n):
    return sum(i for i in range(1, n) if n % i == 0)

pairs = [(a, d(a)) for a in range(2, 1500) if d(a) > a and d(d(a)) == a]
print(pairs)
