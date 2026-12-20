def is_armstrong(n):
    digits = str(n)
    power = len(digits)
    return n == sum(int(d) ** power for d in digits)

print(is_armstrong(153), is_armstrong(154))
print([n for n in range(1, 10000) if is_armstrong(n)])
