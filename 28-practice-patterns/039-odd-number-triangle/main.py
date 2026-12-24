odd = 1
for i in range(1, 6):
    row = []
    for _ in range(i):
        row.append(odd)
        odd += 2
    print(" ".join(f"{x:>2}" for x in row))
