def average_speed(distance, time):
    return distance / time

for distance, time in [(100, 2), (150, 2.5), (42, 0.5)]:
    print(f"distance={distance}, time={time} -> {average_speed(distance, time):.2f}")
