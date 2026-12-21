from collections import Counter

LOG = """2026-12-20 09:00:01 INFO server started
2026-12-20 09:05:12 WARNING disk usage 85%
2026-12-20 09:07:45 ERROR database connection lost
2026-12-20 09:08:02 INFO retrying connection
2026-12-20 09:08:10 ERROR retry failed
2026-12-20 09:10:00 INFO server stopped"""

levels = Counter()
errors = []
for line in LOG.splitlines():
    date, time, level, message = line.split(" ", 3)
    levels[level] += 1
    if level == "ERROR":
        errors.append(f"{time} {message}")

print(dict(levels))
print("\n".join(errors))
