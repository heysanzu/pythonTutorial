import math

def volume_of_a_cylinder(radius, height):
    return math.pi * radius ** 2 * height

for radius, height in [(3, 10), (5, 2), (1.5, 8)]:
    print(f"radius={radius}, height={height} -> {volume_of_a_cylinder(radius, height):.2f}")
