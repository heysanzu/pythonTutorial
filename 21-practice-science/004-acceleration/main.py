def acceleration(initial_velocity, final_velocity, time):
    return (final_velocity - initial_velocity) / time

for initial_velocity, final_velocity, time in [(0, 20, 4), (10, 30, 5), (15, 5, 2)]:
    print(f"initial_velocity={initial_velocity}, final_velocity={final_velocity}, time={time} -> {acceleration(initial_velocity, final_velocity, time):.2f}")
