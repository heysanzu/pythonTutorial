import math

def radians_to_degrees(radians):
    return math.degrees(radians)

for radians in [0, 0.5236, 1.5708, 3.1416, 6.2832]:
    print(f"radians={radians} -> {radians_to_degrees(radians):.2f}")
