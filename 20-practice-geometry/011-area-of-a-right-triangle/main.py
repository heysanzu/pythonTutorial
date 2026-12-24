def area_of_a_right_triangle(leg1, leg2):
    return 0.5 * leg1 * leg2

for leg1, leg2 in [(3, 4), (6, 8), (5, 12)]:
    print(f"leg1={leg1}, leg2={leg2} -> {area_of_a_right_triangle(leg1, leg2):.2f}")
