def digit_sum(n):
    total = 0
    while n > 0:
        digit = n % 10
        total += digit
        n //= 10
    return total

for n in (4096, 999, 7, 100):
    print(n, digit_sum(n))
