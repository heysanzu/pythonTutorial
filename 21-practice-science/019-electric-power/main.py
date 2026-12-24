def electric_power(voltage, current):
    return voltage * current

for voltage, current in [(230, 2), (12, 5), (5, 0.5)]:
    print(f"voltage={voltage}, current={current} -> {electric_power(voltage, current):.2f}")
