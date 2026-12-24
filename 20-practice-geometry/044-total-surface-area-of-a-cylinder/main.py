import math

def total_surface_area_of_a_cylinder(radius, height):
    return 2 * math.pi * radius * (radius + height)

for radius, height in [(3, 10), (5, 2), (1.5, 8)]:
    print(f"radius={radius}, height={height} -> {total_surface_area_of_a_cylinder(radius, height):.2f}")
