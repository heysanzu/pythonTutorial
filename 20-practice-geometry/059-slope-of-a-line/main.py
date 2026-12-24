def slope_of_a_line(x1, y1, x2, y2):
    return (y2 - y1) / (x2 - x1)

for x1, y1, x2, y2 in [(0, 0, 4, 8), (1, 2, 3, 10), (2, 5, 6, 1)]:
    print(f"x1={x1}, y1={y1}, x2={x2}, y2={y2} -> {slope_of_a_line(x1, y1, x2, y2):.2f}")
