def energy_used_by_an_appliance_in_kwh(power_watts, hours):
    return power_watts * hours / 1000

for power_watts, hours in [(1500, 2), (60, 10), (2000, 0.5)]:
    print(f"power_watts={power_watts}, hours={hours} -> {energy_used_by_an_appliance_in_kwh(power_watts, hours):.2f}")
