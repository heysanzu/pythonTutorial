def is_power_of_two(n):
    return n > 0 and n & (n - 1) == 0

for n in (1, 2, 6, 16, 18, 1024, 0):
    print(n, is_power_of_two(n), bin(n))
