def sales_commission(sales, commission_percent):
    return sales * commission_percent / 100

for sales, commission_percent in [(50000, 5), (120000, 2.5), (8000, 10)]:
    print(f"sales={sales}, commission_percent={commission_percent} -> {sales_commission(sales, commission_percent):.2f}")
