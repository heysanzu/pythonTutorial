import math

def volume_of_a_regular_tetrahedron(edge):
    return edge ** 3 / (6 * math.sqrt(2))

for edge in [1, 3, 6]:
    print(f"edge={edge} -> {volume_of_a_regular_tetrahedron(edge):.2f}")
