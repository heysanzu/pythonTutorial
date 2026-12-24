def free_fall_distance(time):
    return 0.5 * 9.8 * time ** 2

for time in [1, 2, 5]:
    print(f"time={time} -> {free_fall_distance(time):.2f}")
