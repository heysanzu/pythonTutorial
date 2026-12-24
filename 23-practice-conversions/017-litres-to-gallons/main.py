def litres_to_gallons(litres):
    return litres * 0.264172

for litres in [1, 3.785, 20, 50]:
    print(f"litres={litres} -> {litres_to_gallons(litres):.2f}")
