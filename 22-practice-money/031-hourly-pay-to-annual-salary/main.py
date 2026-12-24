def hourly_pay_to_annual_salary(hourly_rate, hours_per_week):
    return hourly_rate * hours_per_week * 52

for hourly_rate, hours_per_week in [(20, 40), (35.5, 37.5), (15, 20)]:
    print(f"hourly_rate={hourly_rate}, hours_per_week={hours_per_week} -> {hourly_pay_to_annual_salary(hourly_rate, hours_per_week):.2f}")
