def trailing_zeros(n):
    count, power = 0, 5
    while power <= n:
        count += n // power
        power *= 5
    return count

for n in (5, 10, 25, 100, 1000):
    print(n, trailing_zeros(n))
