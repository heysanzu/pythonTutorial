import math

def area_of_a_ring(outer_radius, inner_radius):
    return math.pi * (outer_radius ** 2 - inner_radius ** 2)

for outer_radius, inner_radius in [(5, 3), (10, 8), (7, 2)]:
    print(f"outer_radius={outer_radius}, inner_radius={inner_radius} -> {area_of_a_ring(outer_radius, inner_radius):.2f}")
