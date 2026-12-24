def mod_pow(a, b, m):
    result = 1
    a %= m
    while b:
        if b & 1:
            result = result * a % m
        a = a * a % m
        b >>= 1
    return result

print(mod_pow(2, 10, 1000), mod_pow(3, 200, 13), mod_pow(7, 12345, 100) == pow(7, 12345, 100))
