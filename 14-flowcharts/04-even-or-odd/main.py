def parity(n):
    return "Even" if n % 2 == 0 else "Odd"

for n in (10, 7, 0, -4):
    print(n, parity(n))
