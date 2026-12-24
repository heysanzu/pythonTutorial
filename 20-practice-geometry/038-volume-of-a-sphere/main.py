import math

def volume_of_a_sphere(radius):
    return 4 / 3 * math.pi * radius ** 3

for radius in [1, 3, 7.5]:
    print(f"radius={radius} -> {volume_of_a_sphere(radius):.2f}")
