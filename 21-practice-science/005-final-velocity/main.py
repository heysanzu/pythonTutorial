def final_velocity(initial_velocity, acceleration, time):
    return initial_velocity + acceleration * time

for initial_velocity, acceleration, time in [(0, 9.8, 3), (10, 2, 5), (20, -4, 3)]:
    print(f"initial_velocity={initial_velocity}, acceleration={acceleration}, time={time} -> {final_velocity(initial_velocity, acceleration, time):.2f}")
