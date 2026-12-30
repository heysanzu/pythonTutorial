values = [42, 3.14, "hello", True, None, 2 + 3j, 10 ** 30]

for value in values:
    print(f"{value!r:<32} {type(value).__name__}")

print(7 / 2, 7 // 2, type(7 / 2).__name__)
print(True + True, isinstance(True, int))
print(0.1 + 0.2 == 0.3)
