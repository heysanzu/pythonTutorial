import math

def range_of_a_projectile(speed, angle_degrees):
    return speed ** 2 * math.sin(math.radians(2 * angle_degrees)) / 9.8

for speed, angle_degrees in [(20, 45), (30, 30), (50, 60)]:
    print(f"speed={speed}, angle_degrees={angle_degrees} -> {range_of_a_projectile(speed, angle_degrees):.2f}")
