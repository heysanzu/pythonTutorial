def area_of_a_rectangle(length, width):
    return length * width

for length, width in [(5, 3), (10, 2.5), (7, 7)]:
    print(f"length={length}, width={width} -> {area_of_a_rectangle(length, width)}")
