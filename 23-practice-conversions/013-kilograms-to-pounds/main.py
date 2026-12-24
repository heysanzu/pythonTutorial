def kilograms_to_pounds(kg):
    return kg * 2.20462

for kg in [1, 50, 72.5, 100]:
    print(f"kg={kg} -> {kilograms_to_pounds(kg):.2f}")
