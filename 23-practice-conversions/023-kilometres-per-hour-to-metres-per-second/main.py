def kilometres_per_hour_to_metres_per_second(kmph):
    return kmph / 3.6

for kmph in [18, 36, 72, 100]:
    print(f"kmph={kmph} -> {kilometres_per_hour_to_metres_per_second(kmph):.2f}")
