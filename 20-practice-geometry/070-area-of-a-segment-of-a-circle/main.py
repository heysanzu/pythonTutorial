import math

def area_of_a_segment_of_a_circle(radius, angle_degrees):
    return radius ** 2 / 2 * (math.radians(angle_degrees) - math.sin(math.radians(angle_degrees)))

for radius, angle_degrees in [(5, 90), (10, 60), (6, 120)]:
    print(f"radius={radius}, angle_degrees={angle_degrees} -> {area_of_a_segment_of_a_circle(radius, angle_degrees):.2f}")
