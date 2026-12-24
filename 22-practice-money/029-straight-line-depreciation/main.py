def straight_line_depreciation(cost, salvage_value, life_years):
    return (cost - salvage_value) / life_years

for cost, salvage_value, life_years in [(50000, 5000, 5), (120000, 20000, 10), (8000, 500, 3)]:
    print(f"cost={cost}, salvage_value={salvage_value}, life_years={life_years} -> {straight_line_depreciation(cost, salvage_value, life_years):.2f}")
