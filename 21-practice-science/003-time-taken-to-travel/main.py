def time_taken_to_travel(distance, speed):
    return distance / speed

for distance, speed in [(120, 60), (300, 75), (45, 30)]:
    print(f"distance={distance}, speed={speed} -> {time_taken_to_travel(distance, speed):.2f}")
