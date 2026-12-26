from datetime import datetime, timezone

stamp = 1_800_000_000
d = datetime.fromtimestamp(stamp, tz=timezone.utc)
print(d)
print(int(d.timestamp()))
print(datetime(2026, 12, 25, tzinfo=timezone.utc).timestamp())
