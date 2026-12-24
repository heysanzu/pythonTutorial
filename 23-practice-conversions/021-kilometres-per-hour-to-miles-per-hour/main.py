def kilometres_per_hour_to_miles_per_hour(kmph):
    return kmph * 0.621371

for kmph in [50, 80, 100, 120]:
    print(f"kmph={kmph} -> {kilometres_per_hour_to_miles_per_hour(kmph):.2f}")
