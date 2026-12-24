def torque(force, radius):
    return force * radius

for force, radius in [(10, 0.5), (50, 0.3), (200, 0.15)]:
    print(f"force={force}, radius={radius} -> {torque(force, radius):.2f}")
