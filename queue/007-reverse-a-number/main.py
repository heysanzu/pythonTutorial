def reverse_number(n):
    sign = -1 if n < 0 else 1
    n = abs(n)
    result = 0
    while n:
        result = result * 10 + n % 10
        n //= 10
    return sign * result

for value in (1234, 9000, -582, 7):
    print(value, "->", reverse_number(value))
