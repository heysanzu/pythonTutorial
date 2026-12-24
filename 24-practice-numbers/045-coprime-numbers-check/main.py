from math import gcd

for a, b in ((8, 15), (12, 18), (17, 31), (100, 75)):
    print(a, b, "coprime" if gcd(a, b) == 1 else "not coprime")
