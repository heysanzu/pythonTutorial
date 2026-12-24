import math

def diagonal_of_a_cuboid(length, width, height):
    return math.sqrt(length ** 2 + width ** 2 + height ** 2)

for length, width, height in [(2, 3, 6), (1, 2, 2), (4, 5, 6)]:
    print(f"length={length}, width={width}, height={height} -> {diagonal_of_a_cuboid(length, width, height):.2f}")
