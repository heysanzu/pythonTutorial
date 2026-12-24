import math

def area_of_a_circle_from_diameter(diameter):
    return math.pi * (diameter / 2) ** 2

for diameter in [2, 10, 7]:
    print(f"diameter={diameter} -> {area_of_a_circle_from_diameter(diameter):.2f}")
