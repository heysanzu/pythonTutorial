def reducing_balance_depreciation_value(cost, rate, years):
    return cost * (1 - rate / 100) ** years

for cost, rate, years in [(100000, 15, 3), (50000, 20, 5), (8000, 10, 2)]:
    print(f"cost={cost}, rate={rate}, years={years} -> {reducing_balance_depreciation_value(cost, rate, years):.2f}")
