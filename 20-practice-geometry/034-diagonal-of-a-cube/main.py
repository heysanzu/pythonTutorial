import math

def diagonal_of_a_cube(side):
    return side * math.sqrt(3)

for side in [1, 4, 10]:
    print(f"side={side} -> {diagonal_of_a_cube(side):.2f}")
