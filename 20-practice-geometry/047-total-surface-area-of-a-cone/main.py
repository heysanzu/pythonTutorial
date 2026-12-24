import math

def total_surface_area_of_a_cone(radius, height):
    return math.pi * radius * (radius + math.sqrt(radius ** 2 + height ** 2))

for radius, height in [(3, 4), (5, 12), (6, 8)]:
    print(f"radius={radius}, height={height} -> {total_surface_area_of_a_cone(radius, height):.2f}")
