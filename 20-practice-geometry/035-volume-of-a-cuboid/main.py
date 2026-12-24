def volume_of_a_cuboid(length, width, height):
    return length * width * height

for length, width, height in [(2, 3, 4), (5, 5, 5), (10, 2, 1.5)]:
    print(f"length={length}, width={width}, height={height} -> {volume_of_a_cuboid(length, width, height)}")
