def add(a, b):
    while b:
        a, b = a ^ b, (a & b) << 1
    return a

print(add(5, 7), add(123, 456), add(0, 9))
