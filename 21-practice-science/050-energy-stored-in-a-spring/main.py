def energy_stored_in_a_spring(spring_constant, extension):
    return 0.5 * spring_constant * extension ** 2

for spring_constant, extension in [(200, 0.05), (50, 0.2), (1000, 0.01)]:
    print(f"spring_constant={spring_constant}, extension={extension} -> {energy_stored_in_a_spring(spring_constant, extension):.2f}")
