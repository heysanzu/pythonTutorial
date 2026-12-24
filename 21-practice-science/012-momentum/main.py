def momentum(mass, velocity):
    return mass * velocity

for mass, velocity in [(5, 4), (1200, 25), (0.15, 40)]:
    print(f"mass={mass}, velocity={velocity} -> {momentum(mass, velocity):.2f}")
