def free_fall_speed(time):
    return 9.8 * time

for time in [1, 2, 5]:
    print(f"time={time} -> {free_fall_speed(time):.2f}")
