def volume_of_a_cube(side):
    return side ** 3

for side in [2, 3.5, 10]:
    print(f"side={side} -> {volume_of_a_cube(side)}")
