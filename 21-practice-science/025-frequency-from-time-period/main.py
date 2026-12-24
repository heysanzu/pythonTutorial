def frequency_from_time_period(period):
    return 1 / period

for period in [0.02, 0.5, 2]:
    print(f"period={period} -> {frequency_from_time_period(period):.2f}")
