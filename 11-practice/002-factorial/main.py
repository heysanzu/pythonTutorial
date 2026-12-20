import math

def factorial_loop(n):
    result = 1
    for i in range(2, n + 1):
        result *= i
    return result

def factorial_recursive(n):
    return 1 if n <= 1 else n * factorial_recursive(n - 1)

for n in (0, 1, 5, 10, 20):
    print(n, factorial_loop(n), factorial_recursive(n) == math.factorial(n))
