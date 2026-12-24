def original_price_before_discount(sale_price, discount_percent):
    return sale_price / (1 - discount_percent / 100)

for sale_price, discount_percent in [(900, 10), (1875, 25), (339.15, 15)]:
    print(f"sale_price={sale_price}, discount_percent={discount_percent} -> {original_price_before_discount(sale_price, discount_percent):.2f}")
