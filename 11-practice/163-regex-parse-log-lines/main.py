import re

pattern = re.compile(r"(?P<ip>[\d.]+) - \[(?P<time>[^\]]+)\] \"(?P<method>\w+) (?P<path>\S+)\" (?P<status>\d{3})")
line = '192.168.1.10 - [24/Dec/2026:10:15:32] "GET /index.html" 200'
print(pattern.match(line).groupdict())
