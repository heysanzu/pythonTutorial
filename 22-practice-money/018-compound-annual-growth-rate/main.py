def compound_annual_growth_rate(start_value, end_value, years):
    return ((end_value / start_value) ** (1 / years) - 1) * 100

for start_value, end_value, years in [(1000, 2000, 5), (5000, 8000, 4), (100, 450, 10)]:
    print(f"start_value={start_value}, end_value={end_value}, years={years} -> {compound_annual_growth_rate(start_value, end_value, years):.2f}")
