import math

def volume_of_a_frustum_of_a_cone(r1, r2, height):
    return math.pi * height * (r1 ** 2 + r1 * r2 + r2 ** 2) / 3

for r1, r2, height in [(5, 3, 4), (6, 2, 8), (10, 5, 6)]:
    print(f"r1={r1}, r2={r2}, height={height} -> {volume_of_a_frustum_of_a_cone(r1, r2, height):.2f}")
