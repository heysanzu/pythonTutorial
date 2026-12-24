def surface_area_of_a_cuboid(length, width, height):
    return 2 * (length * width + width * height + height * length)

for length, width, height in [(2, 3, 4), (5, 5, 5), (10, 2, 1.5)]:
    print(f"length={length}, width={width}, height={height} -> {surface_area_of_a_cuboid(length, width, height)}")
