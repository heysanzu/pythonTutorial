from datetime import date

for d in (date(1, 1, 1), date(1970, 1, 1), date(2026, 12, 25)):
    print(d, d.toordinal())
