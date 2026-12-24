import math

def inradius_of_a_triangle(a, b, c):
    return math.sqrt((s := (a + b + c) / 2) * (s - a) * (s - b) * (s - c)) / s

for a, b, c in [(3, 4, 5), (5, 12, 13), (7, 8, 9)]:
    print(f"a={a}, b={b}, c={c} -> {inradius_of_a_triangle(a, b, c):.2f}")
