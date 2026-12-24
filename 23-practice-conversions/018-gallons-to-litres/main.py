def gallons_to_litres(gallons):
    return gallons * 3.78541

for gallons in [1, 5, 10, 0.5]:
    print(f"gallons={gallons} -> {gallons_to_litres(gallons):.2f}")
