import math

def perimeter_of_a_triangle_from_coordinates(x1, y1, x2, y2, x3, y3):
    return math.dist((x1, y1), (x2, y2)) + math.dist((x2, y2), (x3, y3)) + math.dist((x3, y3), (x1, y1))

for x1, y1, x2, y2, x3, y3 in [(0, 0, 4, 0, 0, 3), (1, 1, 5, 1, 3, 6)]:
    print(f"x1={x1}, y1={y1}, x2={x2}, y2={y2}, x3={x3}, y3={y3} -> {perimeter_of_a_triangle_from_coordinates(x1, y1, x2, y2, x3, y3):.2f}")
