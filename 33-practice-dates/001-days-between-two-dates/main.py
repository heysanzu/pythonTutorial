from datetime import date

start, end = date(2026, 1, 1), date(2026, 12, 25)
print((end - start).days, "days")
print((date(2027, 1, 1) - date(2026, 12, 24)).days, "days to the new year")
