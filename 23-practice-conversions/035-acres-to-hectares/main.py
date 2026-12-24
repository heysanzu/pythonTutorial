def acres_to_hectares(acres):
    return acres * 0.404686

for acres in [1, 5, 100, 2.5]:
    print(f"acres={acres} -> {acres_to_hectares(acres):.2f}")
