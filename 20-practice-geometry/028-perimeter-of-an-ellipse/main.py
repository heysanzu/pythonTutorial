import math

def perimeter_of_an_ellipse(semi_major, semi_minor):
    return math.pi * (3 * (semi_major + semi_minor) - math.sqrt((3 * semi_major + semi_minor) * (semi_major + 3 * semi_minor)))

for semi_major, semi_minor in [(5, 3), (10, 4), (6, 6)]:
    print(f"semi_major={semi_major}, semi_minor={semi_minor} -> {perimeter_of_an_ellipse(semi_major, semi_minor):.2f}")
