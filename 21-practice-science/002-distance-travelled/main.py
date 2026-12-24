def distance_travelled(speed, time):
    return speed * time

for speed, time in [(60, 2), (80, 1.5), (25, 4)]:
    print(f"speed={speed}, time={time} -> {distance_travelled(speed, time):.2f}")
