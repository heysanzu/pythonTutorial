def number_of_diagonals_in_a_polygon(sides):
    return sides * (sides - 3) // 2

for sides in [4, 5, 6, 10, 20]:
    print(f"sides={sides} -> {number_of_diagonals_in_a_polygon(sides)}")
