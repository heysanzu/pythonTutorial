import math

def area_of_a_regular_polygon(sides, side_length):
    return sides * side_length ** 2 / (4 * math.tan(math.pi / sides))

for sides, side_length in [(5, 4), (6, 3), (8, 2)]:
    print(f"sides={sides}, side_length={side_length} -> {area_of_a_regular_polygon(sides, side_length):.2f}")
