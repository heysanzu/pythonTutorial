n = 6
for i in range(n):
    up = "".join(chr(65 + k) for k in range(i + 1))
    down = up[-2::-1]
    print(" " * (n - i - 1) + up + down)
