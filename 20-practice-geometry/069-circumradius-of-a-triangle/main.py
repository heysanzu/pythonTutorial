import math

def circumradius_of_a_triangle(a, b, c):
    return a * b * c / (4 * math.sqrt((s := (a + b + c) / 2) * (s - a) * (s - b) * (s - c)))

for a, b, c in [(3, 4, 5), (5, 12, 13), (7, 8, 9)]:
    print(f"a={a}, b={b}, c={c} -> {circumradius_of_a_triangle(a, b, c):.2f}")
