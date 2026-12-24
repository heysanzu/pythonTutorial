def nautical_miles_to_kilometres(nautical_miles):
    return nautical_miles * 1.852

for nautical_miles in [1, 10, 100]:
    print(f"nautical_miles={nautical_miles} -> {nautical_miles_to_kilometres(nautical_miles):.2f}")
