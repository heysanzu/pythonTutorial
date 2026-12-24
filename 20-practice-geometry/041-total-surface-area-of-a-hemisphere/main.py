import math

def total_surface_area_of_a_hemisphere(radius):
    return 3 * math.pi * radius ** 2

for radius in [1, 3, 7.5]:
    print(f"radius={radius} -> {total_surface_area_of_a_hemisphere(radius):.2f}")
