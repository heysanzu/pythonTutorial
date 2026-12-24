import math

def surface_area_of_a_sphere(radius):
    return 4 * math.pi * radius ** 2

for radius in [1, 3, 7.5]:
    print(f"radius={radius} -> {surface_area_of_a_sphere(radius):.2f}")
