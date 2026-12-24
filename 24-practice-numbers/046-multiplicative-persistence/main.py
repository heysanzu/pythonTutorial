from math import prod

def persistence(n):
    steps = 0
    while n > 9:
        n = prod(int(d) for d in str(n))
        steps += 1
    return steps

for n in (39, 999, 77, 679, 6788):
    print(n, persistence(n))
