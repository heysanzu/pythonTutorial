def overtime_pay(hourly_rate, regular_hours, overtime_hours):
    return hourly_rate * regular_hours + hourly_rate * 1.5 * overtime_hours

for hourly_rate, regular_hours, overtime_hours in [(20, 40, 5), (30, 35, 10), (15, 40, 0)]:
    print(f"hourly_rate={hourly_rate}, regular_hours={regular_hours}, overtime_hours={overtime_hours} -> {overtime_pay(hourly_rate, regular_hours, overtime_hours):.2f}")
