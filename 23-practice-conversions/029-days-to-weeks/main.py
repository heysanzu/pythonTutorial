def days_to_weeks(days):
    return days / 7

for days in [7, 30, 365, 100]:
    print(f"days={days} -> {days_to_weeks(days):.2f}")
