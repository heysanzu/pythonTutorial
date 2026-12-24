def profit_amount(selling_price, cost_price):
    return selling_price - cost_price

for selling_price, cost_price in [(120, 100), (550, 480), (90, 75)]:
    print(f"selling_price={selling_price}, cost_price={cost_price} -> {profit_amount(selling_price, cost_price)}")
