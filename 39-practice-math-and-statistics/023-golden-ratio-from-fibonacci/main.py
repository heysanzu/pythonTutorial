a, b = 1, 1
for _ in range(15):
    a, b = b, a + b
    print(b, round(b / a, 8))
print("golden ratio:", round((1 + 5 ** 0.5) / 2, 8))
