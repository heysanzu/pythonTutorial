def area_of_a_triangle(base, height):
    return 0.5 * base * height

for base, height in [(10, 5), (7, 3), (4.5, 2)]:
    print(f"base={base}, height={height} -> {area_of_a_triangle(base, height):.2f}")
