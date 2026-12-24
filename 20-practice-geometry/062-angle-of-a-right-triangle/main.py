import math

def angle_of_a_right_triangle(opposite, adjacent):
    return math.degrees(math.atan2(opposite, adjacent))

for opposite, adjacent in [(1, 1), (3, 4), (5, 12)]:
    print(f"opposite={opposite}, adjacent={adjacent} -> {angle_of_a_right_triangle(opposite, adjacent):.2f}")
