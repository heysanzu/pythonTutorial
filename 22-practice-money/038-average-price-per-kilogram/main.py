def average_price_per_kilogram(total_price, weight_kg):
    return total_price / weight_kg

for total_price, weight_kg in [(120, 2.5), (450, 5), (80, 0.75)]:
    print(f"total_price={total_price}, weight_kg={weight_kg} -> {average_price_per_kilogram(total_price, weight_kg):.2f}")
