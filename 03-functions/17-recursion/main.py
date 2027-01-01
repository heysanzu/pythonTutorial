def factorial(n):
    if n <= 1:
        return 1
    return n * factorial(n - 1)

print([factorial(n) for n in range(8)])

def countdown(n):
    if n == 0:
        print("liftoff")
        return
    print(n)
    countdown(n - 1)

countdown(3)

def sum_digits(n):
    return n if n < 10 else n % 10 + sum_digits(n // 10)

print(sum_digits(4096))

def power(base, exp):
    return 1 if exp == 0 else base * power(base, exp - 1)

print(power(2, 10))

def forever(n):
    return forever(n + 1)

try:
    forever(0)
except RecursionError:
    print("RecursionError: no base case")
