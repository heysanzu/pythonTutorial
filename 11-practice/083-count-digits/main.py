def count_digits(n):
    n = abs(n)
    if n == 0:
        return 1
    count = 0
    while n:
        n //= 10
        count += 1
    return count

for n in (0, 7, 450, -12345, 10 ** 9):
    print(n, count_digits(n), len(str(abs(n))))
