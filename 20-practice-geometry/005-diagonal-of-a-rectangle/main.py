import math

def diagonal_of_a_rectangle(length, width):
    return math.sqrt(length ** 2 + width ** 2)

for length, width in [(3, 4), (5, 12), (8, 6)]:
    print(f"length={length}, width={width} -> {diagonal_of_a_rectangle(length, width):.2f}")
