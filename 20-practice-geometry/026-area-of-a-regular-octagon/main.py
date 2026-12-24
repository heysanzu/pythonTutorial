import math

def area_of_a_regular_octagon(side):
    return 2 * (1 + math.sqrt(2)) * side ** 2

for side in [2, 5, 10]:
    print(f"side={side} -> {area_of_a_regular_octagon(side):.2f}")
