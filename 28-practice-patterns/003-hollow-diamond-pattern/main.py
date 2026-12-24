n = 5
for i in list(range(n)) + list(range(n - 2, -1, -1)):
    if i == 0:
        print(" " * (n - 1) + "*")
    else:
        print(" " * (n - 1 - i) + "*" + " " * (2 * i - 1) + "*")
