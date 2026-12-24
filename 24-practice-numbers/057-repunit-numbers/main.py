r = 0
for _ in range(10):
    r = r * 10 + 1
    print(r, "divisible by 3" if r % 3 == 0 else "")
