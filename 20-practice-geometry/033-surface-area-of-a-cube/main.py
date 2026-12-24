def surface_area_of_a_cube(side):
    return 6 * side ** 2

for side in [2, 3.5, 10]:
    print(f"side={side} -> {surface_area_of_a_cube(side)}")
