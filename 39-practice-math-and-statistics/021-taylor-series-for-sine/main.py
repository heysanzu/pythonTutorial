import math

def taylor_sin(x, terms):
    return sum((-1) ** k * x ** (2 * k + 1) / math.factorial(2 * k + 1) for k in range(terms))

for terms in (1, 2, 3, 5, 8):
    print(terms, round(taylor_sin(1, terms), 8))
print(round(math.sin(1), 8))
