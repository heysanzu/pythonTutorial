def selling_price_after_discount(marked_price, discount_percent):
    return marked_price * (1 - discount_percent / 100)

for marked_price, discount_percent in [(1000, 10), (2500, 25), (399, 15)]:
    print(f"marked_price={marked_price}, discount_percent={discount_percent} -> {selling_price_after_discount(marked_price, discount_percent):.2f}")
