import math

def radius_from_area_of_a_circle(area):
    return math.sqrt(area / math.pi)

for area in [3.1416, 78.5398, 153.938]:
    print(f"area={area} -> {radius_from_area_of_a_circle(area):.2f}")
