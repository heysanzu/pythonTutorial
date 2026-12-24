import math

def area_of_an_ellipse(semi_major, semi_minor):
    return math.pi * semi_major * semi_minor

for semi_major, semi_minor in [(5, 3), (10, 4), (6, 6)]:
    print(f"semi_major={semi_major}, semi_minor={semi_minor} -> {area_of_an_ellipse(semi_major, semi_minor):.2f}")
