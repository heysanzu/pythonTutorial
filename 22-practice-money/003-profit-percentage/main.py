def profit_percentage(cost_price, selling_price):
    return (selling_price - cost_price) / cost_price * 100

for cost_price, selling_price in [(100, 120), (480, 550), (75, 90)]:
    print(f"cost_price={cost_price}, selling_price={selling_price} -> {profit_percentage(cost_price, selling_price):.2f}")
