def displacement_with_constant_acceleration(initial_velocity, acceleration, time):
    return initial_velocity * time + 0.5 * acceleration * time ** 2

for initial_velocity, acceleration, time in [(0, 9.8, 3), (10, 2, 5), (5, 1, 10)]:
    print(f"initial_velocity={initial_velocity}, acceleration={acceleration}, time={time} -> {displacement_with_constant_acceleration(initial_velocity, acceleration, time):.2f}")
