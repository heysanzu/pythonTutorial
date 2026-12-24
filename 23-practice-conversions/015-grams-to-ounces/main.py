def grams_to_ounces(grams):
    return grams * 0.035274

for grams in [28.35, 100, 500, 1000]:
    print(f"grams={grams} -> {grams_to_ounces(grams):.2f}")
