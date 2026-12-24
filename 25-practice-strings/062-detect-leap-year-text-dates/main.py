def valid_date(text):
    try:
        d, m, y = (int(p) for p in text.split("/"))
    except ValueError:
        return False
    leap = y % 4 == 0 and (y % 100 != 0 or y % 400 == 0)
    days = [31, 29 if leap else 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
    return 1 <= m <= 12 and 1 <= d <= days[m - 1]

for text in ("29/02/2024", "29/02/2026", "31/04/2026", "15/08/1947", "bad"):
    print(text, valid_date(text))
