def hours_to_minutes(hours):
    return hours * 60

for hours in [1, 2.5, 24, 0.25]:
    print(f"hours={hours} -> {hours_to_minutes(hours):.2f}")
