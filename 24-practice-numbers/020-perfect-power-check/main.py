def perfect_power(n):
    for b in range(2, n.bit_length() + 1):
        a = round(n ** (1 / b))
        for candidate in (a - 1, a, a + 1):
            if candidate > 1 and candidate ** b == n:
                return candidate, b
    return None

for n in (8, 9, 10, 27, 64, 100, 125, 243):
    print(n, perfect_power(n))
