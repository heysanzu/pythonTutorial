def miles_to_kilometres(miles):
    return miles * 1.609344

for miles in [1, 5, 26.2, 100]:
    print(f"miles={miles} -> {miles_to_kilometres(miles):.2f}")
