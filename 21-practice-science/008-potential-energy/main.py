def potential_energy(mass, height):
    return mass * 9.8 * height

for mass, height in [(2, 10), (50, 3), (1000, 25)]:
    print(f"mass={mass}, height={height} -> {potential_energy(mass, height):.2f}")
