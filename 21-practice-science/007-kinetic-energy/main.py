def kinetic_energy(mass, velocity):
    return 0.5 * mass * velocity ** 2

for mass, velocity in [(2, 3), (10, 5), (1500, 20)]:
    print(f"mass={mass}, velocity={velocity} -> {kinetic_energy(mass, velocity):.2f}")
