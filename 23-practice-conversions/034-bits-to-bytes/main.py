def bits_to_bytes(bits):
    return bits / 8

for bits in [8, 64, 1000]:
    print(f"bits={bits} -> {bits_to_bytes(bits):.2f}")
