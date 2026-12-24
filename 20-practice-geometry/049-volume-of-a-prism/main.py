def volume_of_a_prism(base_area, height):
    return base_area * height

for base_area, height in [(12, 5), (30, 2.5), (8, 10)]:
    print(f"base_area={base_area}, height={height} -> {volume_of_a_prism(base_area, height)}")
