def hamming(a, b):
    return bin(a ^ b).count("1")

for a, b in ((1, 4), (93, 73), (0, 255), (7, 7)):
    print(f"{a:>3} {b:>3} {hamming(a, b)}")
