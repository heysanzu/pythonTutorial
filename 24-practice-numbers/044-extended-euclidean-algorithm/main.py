def extended_gcd(a, b):
    if b == 0:
        return a, 1, 0
    g, x, y = extended_gcd(b, a % b)
    return g, y, x - (a // b) * y

for a, b in ((30, 20), (35, 15), (17, 5)):
    g, x, y = extended_gcd(a, b)
    print(f"gcd({a}, {b}) = {g} = {a}*{x} + {b}*{y}")
