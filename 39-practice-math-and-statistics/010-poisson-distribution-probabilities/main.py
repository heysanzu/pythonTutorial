import math

lam = 3
for k in range(9):
    print(k, round(lam ** k * math.exp(-lam) / math.factorial(k), 4))
