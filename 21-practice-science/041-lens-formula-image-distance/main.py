def lens_formula_image_distance(focal_length, object_distance):
    return 1 / (1 / focal_length - 1 / object_distance)

for focal_length, object_distance in [(10, 30), (15, 45), (20, 60)]:
    print(f"focal_length={focal_length}, object_distance={object_distance} -> {lens_formula_image_distance(focal_length, object_distance):.2f}")
