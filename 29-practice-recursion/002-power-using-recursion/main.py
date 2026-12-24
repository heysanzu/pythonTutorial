def power(a, b):
    if b == 0:
        return 1
    half = power(a, b // 2)
    return half * half if b % 2 == 0 else half * half * a

print(power(2, 10), power(3, 13), power(5, 0))
