import math

def hypotenuse_of_a_right_triangle(a, b):
    return math.hypot(a, b)

for a, b in [(3, 4), (5, 12), (8, 15)]:
    print(f"a={a}, b={b} -> {hypotenuse_of_a_right_triangle(a, b):.2f}")
