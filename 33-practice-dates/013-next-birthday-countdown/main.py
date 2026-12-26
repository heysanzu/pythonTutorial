from datetime import date

def days_to_birthday(born, today):
    nxt = date(today.year, born.month, born.day)
    if nxt < today:
        nxt = date(today.year + 1, born.month, born.day)
    return (nxt - today).days

print(days_to_birthday(date(2003, 5, 20), date(2026, 12, 24)))
print(days_to_birthday(date(2003, 12, 25), date(2026, 12, 24)))
