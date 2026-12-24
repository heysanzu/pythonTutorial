def mod_inverse(a, m):
    for x in range(1, m):
        if a * x % m == 1:
            return x
    return None

for a, m in ((3, 11), (10, 17), (4, 8)):
    print(a, m, mod_inverse(a, m), pow(a, -1, m) if mod_inverse(a, m) else "no inverse")
