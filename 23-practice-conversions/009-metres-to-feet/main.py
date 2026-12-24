def metres_to_feet(metres):
    return metres * 3.28084

for metres in [1, 10, 100, 1.75]:
    print(f"metres={metres} -> {metres_to_feet(metres):.2f}")
