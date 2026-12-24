def divisors(n):
    return [d for d in range(1, n) if n % d == 0]

def is_weird(n):
    divs = divisors(n)
    if sum(divs) <= n:
        return False
    sums = {0}
    for d in divs:
        sums |= {s + d for s in sums}
    return n not in sums

print([n for n in range(2, 300) if is_weird(n)])
