n = 5
for i in list(range(n)) + list(range(n - 2, -1, -1)):
    letter = chr(65 + i)
    if i == 0:
        print(" " * (n - 1) + letter)
    else:
        print(" " * (n - 1 - i) + letter + " " * (2 * i - 1) + letter)
