def loss_amount(cost_price, selling_price):
    return cost_price - selling_price

for cost_price, selling_price in [(100, 80), (750, 700), (250, 199)]:
    print(f"cost_price={cost_price}, selling_price={selling_price} -> {loss_amount(cost_price, selling_price)}")
