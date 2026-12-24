def kelvin_to_fahrenheit(kelvin):
    return (kelvin - 273.15) * 9 / 5 + 32

for kelvin in [273.15, 300, 373.15]:
    print(f"kelvin={kelvin} -> {kelvin_to_fahrenheit(kelvin):.2f}")
