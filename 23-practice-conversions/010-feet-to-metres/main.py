def feet_to_metres(feet):
    return feet * 0.3048

for feet in [1, 6, 100, 5.5]:
    print(f"feet={feet} -> {feet_to_metres(feet):.2f}")
