def gravitational_force_between_two_masses(mass1, mass2, distance):
    return 6.674e-11 * mass1 * mass2 / distance ** 2 * 1e11

for mass1, mass2, distance in [(5.97e+24, 70, 6370000.0), (1000, 1000, 10), (50000000000.0, 50000000000.0, 10000.0)]:
    print(f"mass1={mass1}, mass2={mass2}, distance={distance} -> {gravitational_force_between_two_masses(mass1, mass2, distance):.2f}")
