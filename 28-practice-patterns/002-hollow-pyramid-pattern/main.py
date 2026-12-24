rows = 6
for i in range(1, rows + 1):
    if i == rows:
        print("*" * (2 * rows - 1))
    elif i == 1:
        print(" " * (rows - 1) + "*")
    else:
        print(" " * (rows - i) + "*" + " " * (2 * i - 3) + "*")
