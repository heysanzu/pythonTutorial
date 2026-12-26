def next_power(n):
    return 1 if n <= 1 else 1 << (n - 1).bit_length()

print([(n, next_power(n)) for n in (1, 2, 3, 5, 16, 17, 100, 1000)])
