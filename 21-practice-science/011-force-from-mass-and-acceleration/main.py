def force_from_mass_and_acceleration(mass, acceleration):
    return mass * acceleration

for mass, acceleration in [(5, 2), (10, 9.8), (0.5, 20)]:
    print(f"mass={mass}, acceleration={acceleration} -> {force_from_mass_and_acceleration(mass, acceleration):.2f}")
