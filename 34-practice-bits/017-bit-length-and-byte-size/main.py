for n in (0, 1, 255, 256, 65535, 10 ** 9):
    bits = n.bit_length()
    print(f"{n:>11} bits={bits:>2} bytes={max(1, (bits + 7) // 8)}")
