def pounds_to_kilograms(pounds):
    return pounds * 0.453592

for pounds in [1, 150, 200, 12.5]:
    print(f"pounds={pounds} -> {pounds_to_kilograms(pounds):.2f}")
