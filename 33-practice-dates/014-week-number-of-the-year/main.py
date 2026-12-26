from datetime import date

for d in (date(2026, 1, 1), date(2026, 6, 15), date(2026, 12, 31)):
    print(d, d.isocalendar()[:2])
