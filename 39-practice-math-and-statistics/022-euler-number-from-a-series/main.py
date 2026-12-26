import math

e = 0
for n in range(0, 15):
    e += 1 / math.factorial(n)
    print(n, e)
