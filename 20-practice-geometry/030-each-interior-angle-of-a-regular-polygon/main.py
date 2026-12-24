def each_interior_angle_of_a_regular_polygon(sides):
    return (sides - 2) * 180 / sides

for sides in [3, 4, 5, 6, 8]:
    print(f"sides={sides} -> {each_interior_angle_of_a_regular_polygon(sides):.2f}")
