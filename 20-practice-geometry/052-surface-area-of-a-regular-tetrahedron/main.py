import math

def surface_area_of_a_regular_tetrahedron(edge):
    return math.sqrt(3) * edge ** 2

for edge in [1, 3, 6]:
    print(f"edge={edge} -> {surface_area_of_a_regular_tetrahedron(edge):.2f}")
