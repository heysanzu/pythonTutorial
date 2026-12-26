class Safe:
    def __init__(self):
        self.public = 1
        self._protected = 2
        self.__private = 3

s = Safe()
print(s.public, s._protected)
print([a for a in dir(s) if "private" in a.lower()])
print(s._Safe__private)
