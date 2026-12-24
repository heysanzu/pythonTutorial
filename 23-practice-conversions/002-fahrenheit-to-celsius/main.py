def fahrenheit_to_celsius(fahrenheit):
    return (fahrenheit - 32) * 5 / 9

for fahrenheit in [32, 98.6, 212, -40]:
    print(f"fahrenheit={fahrenheit} -> {fahrenheit_to_celsius(fahrenheit):.2f}")
