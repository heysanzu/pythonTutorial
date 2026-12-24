import math

def time_of_flight_of_a_projectile(speed, angle_degrees):
    return 2 * speed * math.sin(math.radians(angle_degrees)) / 9.8

for speed, angle_degrees in [(20, 45), (30, 30), (50, 60)]:
    print(f"speed={speed}, angle_degrees={angle_degrees} -> {time_of_flight_of_a_projectile(speed, angle_degrees):.2f}")
