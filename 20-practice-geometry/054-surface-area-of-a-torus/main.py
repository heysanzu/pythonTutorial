import math

def surface_area_of_a_torus(major_radius, minor_radius):
    return 4 * math.pi ** 2 * major_radius * minor_radius

for major_radius, minor_radius in [(5, 2), (10, 3), (8, 1)]:
    print(f"major_radius={major_radius}, minor_radius={minor_radius} -> {surface_area_of_a_torus(major_radius, minor_radius):.2f}")
