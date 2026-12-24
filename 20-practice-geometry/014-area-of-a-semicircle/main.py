import math

def area_of_a_semicircle(radius):
    return math.pi * radius ** 2 / 2

for radius in [2, 5, 10]:
    print(f"radius={radius} -> {area_of_a_semicircle(radius):.2f}")
