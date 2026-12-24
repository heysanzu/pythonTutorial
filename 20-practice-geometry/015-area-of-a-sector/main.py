import math

def area_of_a_sector(radius, angle_degrees):
    return math.pi * radius ** 2 * angle_degrees / 360

for radius, angle_degrees in [(5, 90), (10, 45), (3, 180)]:
    print(f"radius={radius}, angle_degrees={angle_degrees} -> {area_of_a_sector(radius, angle_degrees):.2f}")
