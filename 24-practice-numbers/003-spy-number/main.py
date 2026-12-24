from math import prod

def is_spy(n):
    digits = [int(d) for d in str(n)]
    return sum(digits) == prod(digits)

print([n for n in range(1, 200) if is_spy(n)])
