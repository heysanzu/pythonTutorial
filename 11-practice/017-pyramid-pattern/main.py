rows = 5

for i in range(1, rows + 1):
    print(" " * (rows - i) + "*" * (2 * i - 1))

print()
width = 2 * rows - 1
for i in list(range(1, rows + 1)) + list(range(rows - 1, 0, -1)):
    print(("*" * (2 * i - 1)).center(width))
