def cubic_metres_to_litres(cubic_metres):
    return cubic_metres * 1000

for cubic_metres in [1, 2.5, 0.001]:
    print(f"cubic_metres={cubic_metres} -> {cubic_metres_to_litres(cubic_metres):.2f}")
