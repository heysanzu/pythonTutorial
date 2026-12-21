rows = 5

for i in range(1, rows + 1):
    print("*" * i)

print()
for i in range(rows, 0, -1):
    print("*" * i)

print()
for i in range(1, rows + 1):
    print(" " * (rows - i) + "*" * i)

print()
for i in range(1, rows + 1):
    print(" ".join(str(n) for n in range(1, i + 1)))
