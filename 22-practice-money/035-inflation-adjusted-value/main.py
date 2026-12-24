def inflation_adjusted_value(amount, inflation_percent, years):
    return amount / (1 + inflation_percent / 100) ** years

for amount, inflation_percent, years in [(100000, 6, 10), (50000, 5, 5), (1000, 8, 20)]:
    print(f"amount={amount}, inflation_percent={inflation_percent}, years={years} -> {inflation_adjusted_value(amount, inflation_percent, years):.2f}")
