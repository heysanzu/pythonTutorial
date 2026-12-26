def is_power_of_two(n):
    return n > 0 and n & (n - 1) == 0

def is_power_of_four(n):
    return is_power_of_two(n) and n & 0x55555555 != 0

for n in (1, 2, 4, 8, 16, 32, 64, 100):
    print(n, is_power_of_two(n), is_power_of_four(n))
