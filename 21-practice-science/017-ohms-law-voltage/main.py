def ohms_law_voltage(current, resistance):
    return current * resistance

for current, resistance in [(2, 5), (0.5, 100), (10, 12)]:
    print(f"current={current}, resistance={resistance} -> {ohms_law_voltage(current, resistance):.2f}")
