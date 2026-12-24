def tip_amount(bill, tip_percent):
    return bill * tip_percent / 100

for bill, tip_percent in [(850, 10), (1200, 15), (450, 20)]:
    print(f"bill={bill}, tip_percent={tip_percent} -> {tip_amount(bill, tip_percent):.2f}")
