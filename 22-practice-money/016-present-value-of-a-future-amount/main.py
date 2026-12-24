def present_value_of_a_future_amount(future_value, rate, years):
    return future_value / (1 + rate / 100) ** years

for future_value, rate, years in [(1628.89, 5, 10), (55180, 7, 15), (702.46, 12, 3)]:
    print(f"future_value={future_value}, rate={rate}, years={years} -> {present_value_of_a_future_amount(future_value, rate, years):.2f}")
