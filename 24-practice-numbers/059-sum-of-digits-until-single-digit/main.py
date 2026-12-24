def digital_root(n):
    while n > 9:
        n = sum(int(d) for d in str(n))
    return n

for n in (38, 999, 123456789, 5):
    print(n, digital_root(n), 1 + (n - 1) % 9)
