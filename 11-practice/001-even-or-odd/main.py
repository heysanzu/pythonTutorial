def parity(n):
    return "even" if n % 2 == 0 else "odd"

for number in (0, 7, 12, -3, 100):
    print(number, "is", parity(number))
