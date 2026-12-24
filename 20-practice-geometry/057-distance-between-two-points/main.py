import math

def distance_between_two_points(x1, y1, x2, y2):
    return math.dist((x1, y1), (x2, y2))

for x1, y1, x2, y2 in [(0, 0, 3, 4), (1, 2, 4, 6), (-2, -3, 2, 3)]:
    print(f"x1={x1}, y1={y1}, x2={x2}, y2={y2} -> {distance_between_two_points(x1, y1, x2, y2):.2f}")
