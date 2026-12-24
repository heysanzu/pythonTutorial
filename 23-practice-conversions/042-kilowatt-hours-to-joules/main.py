def kilowatt_hours_to_joules(kwh):
    return kwh * 3600000

for kwh in [1, 2.5, 0.1]:
    print(f"kwh={kwh} -> {kilowatt_hours_to_joules(kwh):.2f}")
