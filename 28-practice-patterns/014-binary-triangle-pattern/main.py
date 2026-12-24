bit = 1
for i in range(1, 7):
    row = []
    for _ in range(i):
        row.append(str(bit))
        bit ^= 1
    print(" ".join(row))
