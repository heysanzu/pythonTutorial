from datetime import date, timedelta

class Book:
    def __init__(self, title):
        self.title, self.due = title, None

    def borrow(self, today):
        if self.due:
            raise RuntimeError("already borrowed")
        self.due = today + timedelta(days=14)

    def late_fee(self, today, per_day=2):
        return max(0, (today - self.due).days) * per_day if self.due else 0

b = Book("Python Basics")
b.borrow(date(2026, 12, 1))
print(b.due, b.late_fee(date(2026, 12, 10)), b.late_fee(date(2026, 12, 20)))
