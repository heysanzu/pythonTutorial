import math

def volume_of_a_spherical_cap(radius, cap_height):
    return math.pi * cap_height ** 2 * (3 * radius - cap_height) / 3

for radius, cap_height in [(5, 2), (10, 4), (6, 6)]:
    print(f"radius={radius}, cap_height={cap_height} -> {volume_of_a_spherical_cap(radius, cap_height):.2f}")
