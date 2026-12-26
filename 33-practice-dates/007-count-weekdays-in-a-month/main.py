import calendar
from collections import Counter

year, month = 2026, 12
days = calendar.monthrange(year, month)[1]
names = Counter(calendar.day_name[calendar.weekday(year, month, d)] for d in range(1, days + 1))
for name in calendar.day_name:
    print(f"{name:<10}{names[name]}")
