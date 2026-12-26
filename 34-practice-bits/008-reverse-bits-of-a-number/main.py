def reverse_bits(n, width=8):
    result = 0
    for _ in range(width):
        result = (result << 1) | (n & 1)
        n >>= 1
    return result

for n in (1, 6, 13, 128, 200):
    print(f"{n:08b} -> {reverse_bits(n):08b}")
