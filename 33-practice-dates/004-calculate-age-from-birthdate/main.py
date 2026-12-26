from datetime import date

def age(born, today):
    years = today.year - born.year - ((today.month, today.day) < (born.month, born.day))
    months = (today.month - born.month - (today.day < born.day)) % 12
    return years, months

print(age(date(2003, 5, 20), date(2026, 12, 24)))
print(age(date(2000, 12, 25), date(2026, 12, 24)))
