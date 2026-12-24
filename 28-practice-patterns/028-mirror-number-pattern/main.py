n = 6
for i in range(1, n + 1):
    left = "".join(str(k) for k in range(1, i + 1))
    print(left + left[-2::-1] if i > 1 else left)
