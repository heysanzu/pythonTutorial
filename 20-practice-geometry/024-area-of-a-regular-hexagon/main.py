import math

def area_of_a_regular_hexagon(side):
    return 3 * math.sqrt(3) / 2 * side ** 2

for side in [2, 5, 10]:
    print(f"side={side} -> {area_of_a_regular_hexagon(side):.2f}")
