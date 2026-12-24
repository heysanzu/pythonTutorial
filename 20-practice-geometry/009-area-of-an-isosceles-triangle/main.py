import math

def area_of_an_isosceles_triangle(equal_side, base):
    return 0.5 * base * math.sqrt(equal_side ** 2 - (base / 2) ** 2)

for equal_side, base in [(5, 6), (10, 12), (13, 10)]:
    print(f"equal_side={equal_side}, base={base} -> {area_of_an_isosceles_triangle(equal_side, base):.2f}")
