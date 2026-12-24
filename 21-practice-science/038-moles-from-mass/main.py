def moles_from_mass(mass_grams, molar_mass):
    return mass_grams / molar_mass

for mass_grams, molar_mass in [(18, 18), (58.5, 58.5), (100, 40)]:
    print(f"mass_grams={mass_grams}, molar_mass={molar_mass} -> {moles_from_mass(mass_grams, molar_mass):.2f}")
