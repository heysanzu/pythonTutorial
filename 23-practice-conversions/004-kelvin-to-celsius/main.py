def kelvin_to_celsius(kelvin):
    return kelvin - 273.15

for kelvin in [0, 273.15, 300, 373.15]:
    print(f"kelvin={kelvin} -> {kelvin_to_celsius(kelvin):.2f}")
