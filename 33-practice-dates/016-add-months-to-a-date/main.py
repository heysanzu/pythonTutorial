import calendar
from datetime import date

def add_months(d, months):
    index = d.month - 1 + months
    year, month = d.year + index // 12, index % 12 + 1
    return date(year, month, min(d.day, calendar.monthrange(year, month)[1]))

print(add_months(date(2026, 1, 31), 1), add_months(date(2026, 12, 15), 2), add_months(date(2026, 3, 31), -1))
