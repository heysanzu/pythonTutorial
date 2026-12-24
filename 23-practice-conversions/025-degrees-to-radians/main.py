import math

def degrees_to_radians(degrees):
    return math.radians(degrees)

for degrees in [0, 30, 90, 180, 360]:
    print(f"degrees={degrees} -> {degrees_to_radians(degrees):.2f}")
