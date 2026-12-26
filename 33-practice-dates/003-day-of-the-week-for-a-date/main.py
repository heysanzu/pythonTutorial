from datetime import date

for d in (date(1947, 8, 15), date(2000, 1, 1), date(2026, 12, 25)):
    print(d, d.strftime("%A"))
