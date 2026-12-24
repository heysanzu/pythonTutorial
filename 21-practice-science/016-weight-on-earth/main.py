def weight_on_earth(mass):
    return mass * 9.8

for mass in [1, 50, 72.5]:
    print(f"mass={mass} -> {weight_on_earth(mass):.2f}")
