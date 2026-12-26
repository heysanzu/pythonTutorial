from datetime import datetime

fmt = "%H:%M"
for a, b in (("09:30", "17:45"), ("22:15", "23:00"), ("08:00", "08:00")):
    diff = datetime.strptime(b, fmt) - datetime.strptime(a, fmt)
    hours, rest = divmod(diff.seconds, 3600)
    print(a, "to", b, f"= {hours}h {rest // 60}m")
