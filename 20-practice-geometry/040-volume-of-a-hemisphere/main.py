import math

def volume_of_a_hemisphere(radius):
    return 2 / 3 * math.pi * radius ** 3

for radius in [1, 3, 7.5]:
    print(f"radius={radius} -> {volume_of_a_hemisphere(radius):.2f}")
