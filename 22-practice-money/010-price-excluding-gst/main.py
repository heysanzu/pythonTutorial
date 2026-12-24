def price_excluding_gst(total_price, gst_percent):
    return total_price / (1 + gst_percent / 100)

for total_price, gst_percent in [(1180, 18), (262.5, 5), (5600, 12)]:
    print(f"total_price={total_price}, gst_percent={gst_percent} -> {price_excluding_gst(total_price, gst_percent):.2f}")
