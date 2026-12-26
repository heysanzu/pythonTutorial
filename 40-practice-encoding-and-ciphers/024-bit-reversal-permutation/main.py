def bit_reverse(n, bits):
    return int(f"{n:0{bits}b}"[::-1], 2)

print([bit_reverse(i, 3) for i in range(8)])
print([bit_reverse(i, 4) for i in range(16)])
