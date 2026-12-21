def factorial(n):
    fact = 1
    i = 1
    while i <= n:
        fact = fact * i
        i = i + 1
    return fact

for n in (0, 1, 5, 10):
    print(f"{n}! = {factorial(n)}")
