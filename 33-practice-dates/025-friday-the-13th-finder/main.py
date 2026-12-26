from datetime import date

print([date(2026, m, 13).strftime("%B") for m in range(1, 13) if date(2026, m, 13).weekday() == 4])
print([date(2028, m, 13).strftime("%B") for m in range(1, 13) if date(2028, m, 13).weekday() == 4])
