def celsius_to_kelvin(celsius):
    return celsius + 273.15

for celsius in [0, 25, 100, -40]:
    print(f"celsius={celsius} -> {celsius_to_kelvin(celsius):.2f}")
