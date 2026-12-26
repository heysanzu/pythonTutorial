def by_loop(n):
    return sum(range(1, n + 1))

def by_formula(n):
    return n * (n + 1) // 2

for n in (10, 100, 1_000_000):
    print(n, by_loop(n), by_formula(n))
