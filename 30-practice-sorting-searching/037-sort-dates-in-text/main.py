from datetime import datetime

dates = ["15-08-1947", "26-01-1950", "02-10-1869", "14-11-1889"]
print(sorted(dates, key=lambda d: datetime.strptime(d, "%d-%m-%Y")))
