def future_value_of_a_lump_sum(present_value, rate, years):
    return present_value * (1 + rate / 100) ** years

for present_value, rate, years in [(1000, 5, 10), (20000, 7, 15), (500, 12, 3)]:
    print(f"present_value={present_value}, rate={rate}, years={years} -> {future_value_of_a_lump_sum(present_value, rate, years):.2f}")
