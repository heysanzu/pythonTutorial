from datetime import datetime

d = datetime(2026, 12, 25, 9, 5, 30)
text = d.isoformat()
print(text, datetime.fromisoformat(text) == d)
