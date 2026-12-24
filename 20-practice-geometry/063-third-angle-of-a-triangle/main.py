def third_angle_of_a_triangle(angle1, angle2):
    return 180 - angle1 - angle2

for angle1, angle2 in [(60, 60), (90, 30), (45, 65)]:
    print(f"angle1={angle1}, angle2={angle2} -> {third_angle_of_a_triangle(angle1, angle2)}")
