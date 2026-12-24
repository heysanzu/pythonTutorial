def kilometres_to_miles(km):
    return km * 0.621371

for km in [1, 5, 42.195, 100]:
    print(f"km={km} -> {kilometres_to_miles(km):.2f}")
