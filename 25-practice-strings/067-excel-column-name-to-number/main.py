def column_number(name):
    n = 0
    for c in name:
        n = n * 26 + ord(c) - 64
    return n

print([column_number(c) for c in ("A", "Z", "AA", "AZ", "ZZ", "AAA")])
