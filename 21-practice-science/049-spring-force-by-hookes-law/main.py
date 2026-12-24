def spring_force_by_hookes_law(spring_constant, extension):
    return spring_constant * extension

for spring_constant, extension in [(200, 0.05), (50, 0.2), (1000, 0.01)]:
    print(f"spring_constant={spring_constant}, extension={extension} -> {spring_force_by_hookes_law(spring_constant, extension):.2f}")
