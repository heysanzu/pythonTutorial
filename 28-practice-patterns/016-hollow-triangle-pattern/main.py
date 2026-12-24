n = 7
for i in range(1, n + 1):
    if i in (1, n):
        print("*" * i)
    else:
        print("*" + " " * (i - 2) + "*")
