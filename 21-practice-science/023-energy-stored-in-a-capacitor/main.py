def energy_stored_in_a_capacitor(capacitance, voltage):
    return 0.5 * capacitance * voltage ** 2

for capacitance, voltage in [(0.001, 12), (0.0047, 5), (0.01, 9)]:
    print(f"capacitance={capacitance}, voltage={voltage} -> {energy_stored_in_a_capacitor(capacitance, voltage):.2f}")
