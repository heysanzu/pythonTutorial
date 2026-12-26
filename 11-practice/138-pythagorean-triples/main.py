from math import isqrt

def triples(limit):
    found = []
    for a in range(1, limit):
        for b in range(a, limit):
            c = isqrt(a * a + b * b)
            if c <= limit and c * c == a * a + b * b:
                found.append((a, b, c))
    return found

result = triples(30)
print(len(result), result)
