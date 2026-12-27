import re

post = "Learning #python with @heysanzu today! #coding #100DaysOfCode"
print(re.findall(r"#\w+", post))
print(re.findall(r"@\w+", post))
