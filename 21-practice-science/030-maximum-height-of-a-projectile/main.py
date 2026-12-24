import math

def maximum_height_of_a_projectile(speed, angle_degrees):
    return (speed * math.sin(math.radians(angle_degrees))) ** 2 / (2 * 9.8)

for speed, angle_degrees in [(20, 45), (30, 30), (50, 60)]:
    print(f"speed={speed}, angle_degrees={angle_degrees} -> {maximum_height_of_a_projectile(speed, angle_degrees):.2f}")
