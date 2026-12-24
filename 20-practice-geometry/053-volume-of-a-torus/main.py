import math

def volume_of_a_torus(major_radius, minor_radius):
    return 2 * math.pi ** 2 * major_radius * minor_radius ** 2

for major_radius, minor_radius in [(5, 2), (10, 3), (8, 1)]:
    print(f"major_radius={major_radius}, minor_radius={minor_radius} -> {volume_of_a_torus(major_radius, minor_radius):.2f}")
