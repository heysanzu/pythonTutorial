def is_buzz(n):
    return n % 10 == 7 or n % 7 == 0

print([n for n in range(1, 60) if is_buzz(n)])
