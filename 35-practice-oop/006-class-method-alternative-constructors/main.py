class Date:
    def __init__(self, y, m, d):
        self.y, self.m, self.d = y, m, d

    @classmethod
    def from_string(cls, text):
        return cls(*map(int, text.split("-")))

    def __str__(self):
        return f"{self.d:02d}/{self.m:02d}/{self.y}"

print(Date(2026, 12, 25), Date.from_string("1947-08-15"))
