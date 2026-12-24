def perimeter_of_a_rectangle(length, width):
    return 2 * (length + width)

for length, width in [(5, 3), (10, 2.5), (7, 7)]:
    print(f"length={length}, width={width} -> {perimeter_of_a_rectangle(length, width)}")
