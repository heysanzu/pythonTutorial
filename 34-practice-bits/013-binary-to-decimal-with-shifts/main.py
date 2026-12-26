def to_decimal(bits):
    n = 0
    for b in bits:
        n = (n << 1) | int(b)
    return n

print(to_decimal("101101"), to_decimal("11111111"), int("101101", 2))
