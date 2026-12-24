def price_including_gst(price, gst_percent):
    return price * (1 + gst_percent / 100)

for price, gst_percent in [(1000, 18), (250, 5), (5000, 12)]:
    print(f"price={price}, gst_percent={gst_percent} -> {price_including_gst(price, gst_percent):.2f}")
