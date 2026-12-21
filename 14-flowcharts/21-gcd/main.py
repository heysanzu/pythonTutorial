def gcd(a, b):
    while b != 0:
        temp = b
        b = a % b
        a = temp
    return a

for a, b in ((48, 18), (17, 5), (100, 75)):
    print(f"gcd({a}, {b}) = {gcd(a, b)}")
