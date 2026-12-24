import math

def arc_length_of_a_circle(radius, angle_degrees):
    return 2 * math.pi * radius * angle_degrees / 360

for radius, angle_degrees in [(5, 90), (10, 45), (3, 180)]:
    print(f"radius={radius}, angle_degrees={angle_degrees} -> {arc_length_of_a_circle(radius, angle_degrees):.2f}")
