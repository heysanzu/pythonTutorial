def moment_of_inertia_of_a_solid_sphere(mass, radius):
    return 2 / 5 * mass * radius ** 2

for mass, radius in [(1, 1), (5, 0.2), (10, 0.5)]:
    print(f"mass={mass}, radius={radius} -> {moment_of_inertia_of_a_solid_sphere(mass, radius):.2f}")
