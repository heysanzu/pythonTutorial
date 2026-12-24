def horsepower_to_watts(hp):
    return hp * 745.7

for hp in [1, 5, 100]:
    print(f"hp={hp} -> {horsepower_to_watts(hp):.2f}")
