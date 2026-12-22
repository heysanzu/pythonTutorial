def binary_to_decimal(bits):
    total = 0
    for bit in bits:
        total = total * 2 + int(bit)
    return total

for bits in ("1", "1010", "101101", "11111111"):
    print(bits, "->", binary_to_decimal(bits), int(bits, 2))
