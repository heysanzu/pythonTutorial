import math

def area_of_an_equilateral_triangle(side):
    return math.sqrt(3) / 4 * side ** 2

for side in [2, 5, 10]:
    print(f"side={side} -> {area_of_an_equilateral_triangle(side):.2f}")
