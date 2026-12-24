def profit_margin_percentage(cost_price, selling_price):
    return (selling_price - cost_price) / selling_price * 100

for cost_price, selling_price in [(80, 100), (200, 260), (15, 18)]:
    print(f"cost_price={cost_price}, selling_price={selling_price} -> {profit_margin_percentage(cost_price, selling_price):.2f}")
