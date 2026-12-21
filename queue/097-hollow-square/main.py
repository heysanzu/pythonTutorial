size = 6

for i in range(size):
    row = ""
    for j in range(size):
        on_edge = i in (0, size - 1) or j in (0, size - 1)
        row += "* " if on_edge else "  "
    print(row.rstrip())
