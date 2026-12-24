def minutes_to_seconds(minutes):
    return minutes * 60

for minutes in [1, 5, 90, 0.5]:
    print(f"minutes={minutes} -> {minutes_to_seconds(minutes):.2f}")
