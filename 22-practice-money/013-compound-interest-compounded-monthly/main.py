def compound_interest_compounded_monthly(principal, rate, years):
    return principal * (1 + rate / 1200) ** (12 * years)

for principal, rate, years in [(10000, 8, 5), (5000, 6.5, 3), (25000, 10, 10)]:
    print(f"principal={principal}, rate={rate}, years={years} -> {compound_interest_compounded_monthly(principal, rate, years):.2f}")
