def sum_of_interior_angles_of_a_polygon(sides):
    return (sides - 2) * 180

for sides in [3, 4, 5, 6, 10]:
    print(f"sides={sides} -> {sum_of_interior_angles_of_a_polygon(sides)}")
