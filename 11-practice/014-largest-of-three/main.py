def largest_manual(a, b, c):
    if a >= b and a >= c:
        return a
    if b >= a and b >= c:
        return b
    return c

for trio in ((3, 9, 5), (10, 2, 10), (-1, -7, -3)):
    print(trio, largest_manual(*trio), max(trio))
