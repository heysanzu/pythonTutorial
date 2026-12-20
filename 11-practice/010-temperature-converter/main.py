def to_celsius(value, unit):
    return {"C": value, "F": (value - 32) * 5 / 9, "K": value - 273.15}[unit]

def from_celsius(value, unit):
    return {"C": value, "F": value * 9 / 5 + 32, "K": value + 273.15}[unit]

def convert(value, source, target):
    return from_celsius(to_celsius(value, source), target)

print(f"{convert(100, 'C', 'F'):.1f} F")
print(f"{convert(32, 'F', 'C'):.1f} C")
print(f"{convert(0, 'C', 'K'):.2f} K")
print(f"{convert(300, 'K', 'F'):.1f} F")
