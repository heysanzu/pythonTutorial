def count_bits(n):
    count = 0
    while n:
        n &= n - 1
        count += 1
    return count

for n in (0, 1, 7, 8, 255, 1023):
    print(n, bin(n), count_bits(n))
