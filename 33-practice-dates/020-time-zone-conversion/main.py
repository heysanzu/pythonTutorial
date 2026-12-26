from datetime import datetime
from zoneinfo import ZoneInfo

moment = datetime(2026, 12, 25, 12, 0, tzinfo=ZoneInfo("UTC"))
for zone in ("Asia/Kolkata", "Europe/London", "America/New_York", "Asia/Tokyo"):
    print(f"{zone:<20}{moment.astimezone(ZoneInfo(zone)):%Y-%m-%d %H:%M}")
