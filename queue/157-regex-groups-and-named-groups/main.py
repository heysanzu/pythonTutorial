import re

m = re.search(r"(?P<year>\d{4})-(?P<month>\d{2})-(?P<day>\d{2})", "Released on 2026-12-25.")
print(m.group("year"), m.group("month"), m.group("day"))
print(m.groupdict())
print(m.groups())
