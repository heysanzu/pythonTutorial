def gray_codes(bits):
    return [format(i ^ (i >> 1), f"0{bits}b") for i in range(2 ** bits)]

codes = gray_codes(3)
print(codes)
print(all(sum(a != b for a, b in zip(x, y)) == 1 for x, y in zip(codes, codes[1:])))
