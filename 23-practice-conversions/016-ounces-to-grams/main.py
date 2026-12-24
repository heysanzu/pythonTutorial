def ounces_to_grams(ounces):
    return ounces * 28.3495

for ounces in [1, 4, 16, 8.5]:
    print(f"ounces={ounces} -> {ounces_to_grams(ounces):.2f}")
