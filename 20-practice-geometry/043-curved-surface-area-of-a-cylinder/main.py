import math

def curved_surface_area_of_a_cylinder(radius, height):
    return 2 * math.pi * radius * height

for radius, height in [(3, 10), (5, 2), (1.5, 8)]:
    print(f"radius={radius}, height={height} -> {curved_surface_area_of_a_cylinder(radius, height):.2f}")
