def ideal_gas_pressure(moles, temperature_kelvin, volume_litres):
    return moles * 0.0821 * temperature_kelvin / volume_litres

for moles, temperature_kelvin, volume_litres in [(1, 273, 22.4), (2, 300, 10), (0.5, 350, 5)]:
    print(f"moles={moles}, temperature_kelvin={temperature_kelvin}, volume_litres={volume_litres} -> {ideal_gas_pressure(moles, temperature_kelvin, volume_litres):.2f}")
