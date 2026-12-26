FACTORS = {
    "length": {"m": 1, "km": 1000, "cm": 0.01, "mile": 1609.344, "ft": 0.3048},
    "weight": {"kg": 1, "g": 0.001, "lb": 0.45359237, "tonne": 1000},
    "volume": {"l": 1, "ml": 0.001, "gallon": 3.78541},
}

def convert(value, kind, source, target):
    table = FACTORS[kind]
    return value * table[source] / table[target]

print(round(convert(5, "length", "km", "mile"), 3))
print(round(convert(150, "weight", "lb", "kg"), 2))
print(round(convert(2, "volume", "gallon", "ml"), 1))
