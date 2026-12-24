def sip_future_value(monthly_amount, annual_rate, years):
    return monthly_amount * (((1 + annual_rate / 1200) ** (12 * years) - 1) / (annual_rate / 1200)) * (1 + annual_rate / 1200)

for monthly_amount, annual_rate, years in [(5000, 12, 10), (2000, 10, 5), (10000, 8, 20)]:
    print(f"monthly_amount={monthly_amount}, annual_rate={annual_rate}, years={years} -> {sip_future_value(monthly_amount, annual_rate, years):.2f}")
