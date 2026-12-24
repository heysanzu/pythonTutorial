import re

html = "<p>Learn <b>Python</b> at <a href='#'>home</a>.</p>"
print(re.sub(r"<[^>]+>", "", html))
