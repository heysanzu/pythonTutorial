def celsius_to_fahrenheit(celsius):
    return celsius * 9 / 5 + 32

for celsius in [0, 37, 100, -40]:
    print(f"celsius={celsius} -> {celsius_to_fahrenheit(celsius):.2f}")
