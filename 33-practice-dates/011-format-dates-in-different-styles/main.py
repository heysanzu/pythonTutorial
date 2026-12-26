from datetime import datetime

d = datetime(2026, 12, 25, 18, 30)
for fmt in ("%d/%m/%Y", "%B %d, %Y", "%d %b %y", "%A, %d %B %Y", "%I:%M %p", "%Y-%m-%dT%H:%M"):
    print(f"{fmt:<18}{d.strftime(fmt)}")
