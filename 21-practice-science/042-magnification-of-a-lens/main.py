def magnification_of_a_lens(image_distance, object_distance):
    return image_distance / object_distance

for image_distance, object_distance in [(15, 30), (20, 10), (5, 25)]:
    print(f"image_distance={image_distance}, object_distance={object_distance} -> {magnification_of_a_lens(image_distance, object_distance):.2f}")
