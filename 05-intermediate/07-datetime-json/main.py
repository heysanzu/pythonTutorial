import json
from datetime import datetime, timedelta

now = datetime.now()
print(now.strftime("%d %B %Y, %H:%M"))

parsed = datetime.strptime("2026-12-20", "%Y-%m-%d")
print(parsed + timedelta(days=30))
print((datetime(2027, 1, 1) - parsed).days, "days left")

data = {"name": "Sam", "skills": ["python", "ml"], "active": True}
text = json.dumps(data, indent=2)
print(text)

back = json.loads(text)
print(back["skills"][0])
