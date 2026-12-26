from datetime import date, timedelta

today = date(2026, 12, 24)
for days in (7, 30, 100, -45):
    print(f"{days:>4} days:", today + timedelta(days=days))
