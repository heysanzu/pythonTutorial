import calendar

for m in range(1, 13):
    print(f"{calendar.month_name[m]:<10}{calendar.monthrange(2028, m)[1]}")
