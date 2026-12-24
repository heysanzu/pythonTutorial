def hamming(a, b):
    if len(a) != len(b):
        raise ValueError("strings must have equal length")
    return sum(x != y for x, y in zip(a, b))

print(hamming("karolin", "kathrin"))
print(hamming("1011101", "1001001"))
