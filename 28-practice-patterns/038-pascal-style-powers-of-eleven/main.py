from math import comb

for n in range(6):
    row = [comb(n, k) for k in range(n + 1)]
    print("".join(map(str, row)), 11 ** n)
