import math

def side_of_a_square_from_its_diagonal(diagonal):
    return diagonal / math.sqrt(2)

for diagonal in [1.4142, 5, 10]:
    print(f"diagonal={diagonal} -> {side_of_a_square_from_its_diagonal(diagonal):.2f}")
