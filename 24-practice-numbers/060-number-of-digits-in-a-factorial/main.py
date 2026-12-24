import math

def digits_in_factorial(n):
    return int(sum(math.log10(i) for i in range(1, n + 1))) + 1

for n in (10, 50, 100):
    print(n, digits_in_factorial(n), len(str(math.factorial(n))))
