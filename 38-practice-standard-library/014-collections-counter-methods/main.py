from collections import Counter

c = Counter("hello world")
print(c.most_common(3))
c.update("loop")
c.subtract("hh")
print(c["l"], c["h"], sorted(c.elements())[:6])
