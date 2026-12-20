def gcd(a, b):
    while b:
        a, b = b, a % b
    return a

def lcm(a, b):
    return a * b // gcd(a, b)

for a, b in ((12, 18), (17, 5), (100, 75)):
    print(f"gcd({a}, {b}) = {gcd(a, b)}   lcm = {lcm(a, b)}")
