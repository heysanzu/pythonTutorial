def ohms_law_current(voltage, resistance):
    return voltage / resistance

for voltage, resistance in [(12, 4), (230, 50), (5, 1000)]:
    print(f"voltage={voltage}, resistance={resistance} -> {ohms_law_current(voltage, resistance):.2f}")
