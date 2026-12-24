from math import isqrt

def is_tech(n):
    text = str(n)
    if len(text) % 2:
        return False
    half = len(text) // 2
    total = int(text[:half]) + int(text[half:])
    return total * total == n

print([n for n in range(10, 10000) if is_tech(n)])
