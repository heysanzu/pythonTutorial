def area_of_a_triangle_from_coordinates(x1, y1, x2, y2, x3, y3):
    return abs(x1 * (y2 - y3) + x2 * (y3 - y1) + x3 * (y1 - y2)) / 2

for x1, y1, x2, y2, x3, y3 in [(0, 0, 4, 0, 0, 3), (1, 1, 5, 1, 3, 6), (-2, 0, 2, 0, 0, 5)]:
    print(f"x1={x1}, y1={y1}, x2={x2}, y2={y2}, x3={x3}, y3={y3} -> {area_of_a_triangle_from_coordinates(x1, y1, x2, y2, x3, y3):.2f}")
