import math

def slant_height_of_a_cone(radius, height):
    return math.sqrt(radius ** 2 + height ** 2)

for radius, height in [(3, 4), (5, 12), (6, 8)]:
    print(f"radius={radius}, height={height} -> {slant_height_of_a_cone(radius, height):.2f}")
