def miles_per_hour_to_kilometres_per_hour(mph):
    return mph * 1.609344

for mph in [30, 60, 65, 100]:
    print(f"mph={mph} -> {miles_per_hour_to_kilometres_per_hour(mph):.2f}")
