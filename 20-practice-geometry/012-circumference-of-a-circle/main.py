import math

def circumference_of_a_circle(radius):
    return 2 * math.pi * radius

for radius in [1, 3.5, 10]:
    print(f"radius={radius} -> {circumference_of_a_circle(radius):.2f}")
