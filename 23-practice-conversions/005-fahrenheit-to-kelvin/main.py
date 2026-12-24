def fahrenheit_to_kelvin(fahrenheit):
    return (fahrenheit - 32) * 5 / 9 + 273.15

for fahrenheit in [32, 98.6, 212]:
    print(f"fahrenheit={fahrenheit} -> {fahrenheit_to_kelvin(fahrenheit):.2f}")
