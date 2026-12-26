from datetime import date, timedelta

def business_days(start, end):
    count, d = 0, start
    while d < end:
        if d.weekday() < 5:
            count += 1
        d += timedelta(days=1)
    return count

print(business_days(date(2026, 12, 1), date(2026, 12, 25)))
