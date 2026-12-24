def area_of_a_parallelogram(base, height):
    return base * height

for base, height in [(8, 5), (10, 4.5), (6, 6)]:
    print(f"base={base}, height={height} -> {area_of_a_parallelogram(base, height)}")
