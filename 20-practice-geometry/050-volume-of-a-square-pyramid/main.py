def volume_of_a_square_pyramid(base_side, height):
    return base_side ** 2 * height / 3

for base_side, height in [(3, 5), (6, 4), (10, 9)]:
    print(f"base_side={base_side}, height={height} -> {volume_of_a_square_pyramid(base_side, height):.2f}")
