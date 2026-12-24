def midpoint_of_a_line_segment(x1, y1, x2, y2):
    return ((x1 + x2) / 2, (y1 + y2) / 2)

for x1, y1, x2, y2 in [(0, 0, 4, 6), (2, 3, 8, 9), (-2, -4, 6, 2)]:
    print(f"x1={x1}, y1={y1}, x2={x2}, y2={y2} -> {midpoint_of_a_line_segment(x1, y1, x2, y2)}")
