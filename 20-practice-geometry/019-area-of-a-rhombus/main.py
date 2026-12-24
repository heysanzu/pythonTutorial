def area_of_a_rhombus(diagonal1, diagonal2):
    return diagonal1 * diagonal2 / 2

for diagonal1, diagonal2 in [(6, 8), (10, 12), (5, 5)]:
    print(f"diagonal1={diagonal1}, diagonal2={diagonal2} -> {area_of_a_rhombus(diagonal1, diagonal2):.2f}")
