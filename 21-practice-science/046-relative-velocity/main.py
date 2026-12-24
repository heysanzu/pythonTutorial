def relative_velocity(velocity_a, velocity_b):
    return velocity_a - velocity_b

for velocity_a, velocity_b in [(80, 60), (30, -20), (100, 100)]:
    print(f"velocity_a={velocity_a}, velocity_b={velocity_b} -> {relative_velocity(velocity_a, velocity_b)}")
