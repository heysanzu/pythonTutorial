def count_divisors(n):
    count = 0
    for d in range(1, int(n ** 0.5) + 1):
        if n % d == 0:
            count += 1 if d * d == n else 2
    return count

for n in (1, 12, 36, 97, 360):
    print(n, count_divisors(n))
