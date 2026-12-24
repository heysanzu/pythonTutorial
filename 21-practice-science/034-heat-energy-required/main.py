def heat_energy_required(mass, specific_heat, temperature_change):
    return mass * specific_heat * temperature_change

for mass, specific_heat, temperature_change in [(2, 4.18, 50), (0.5, 0.9, 100), (1, 4.18, 80)]:
    print(f"mass={mass}, specific_heat={specific_heat}, temperature_change={temperature_change} -> {heat_energy_required(mass, specific_heat, temperature_change):.2f}")
