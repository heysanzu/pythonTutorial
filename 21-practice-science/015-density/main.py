def density(mass, volume):
    return mass / volume

for mass, volume in [(10, 2), (7.8, 1), (2700, 3)]:
    print(f"mass={mass}, volume={volume} -> {density(mass, volume):.2f}")
