def area_of_a_kite(diagonal1, diagonal2):
    return diagonal1 * diagonal2 / 2

for diagonal1, diagonal2 in [(8, 6), (10, 7), (12, 9)]:
    print(f"diagonal1={diagonal1}, diagonal2={diagonal2} -> {area_of_a_kite(diagonal1, diagonal2):.2f}")
