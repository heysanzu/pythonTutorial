for p in (5, 7, 11, 13):
    print(p, all(pow(a, p - 1, p) == 1 for a in range(1, p)))
print("non prime 15:", all(pow(a, 14, 15) == 1 for a in range(1, 15)))
