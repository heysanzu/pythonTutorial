def divisor_sum(n):
    return sum(d for d in range(1, n) if n % d == 0)

def kind(n):
    total = divisor_sum(n)
    return "perfect" if total == n else "abundant" if total > n else "deficient"

for n in (6, 12, 15, 28, 18, 20):
    print(n, kind(n))
