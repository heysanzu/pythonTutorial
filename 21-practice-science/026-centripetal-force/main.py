def centripetal_force(mass, velocity, radius):
    return mass * velocity ** 2 / radius

for mass, velocity, radius in [(1000, 20, 50), (0.5, 10, 2), (70, 8, 15)]:
    print(f"mass={mass}, velocity={velocity}, radius={radius} -> {centripetal_force(mass, velocity, radius):.2f}")
