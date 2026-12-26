class Library:
    def __init__(self):
        self.books = {}
        self.issued = {}

    def add_book(self, title, copies=1):
        self.books[title] = self.books.get(title, 0) + copies

    def issue(self, title, member):
        if self.books.get(title, 0) == 0:
            return f"'{title}' is not available"
        self.books[title] -= 1
        self.issued.setdefault(member, []).append(title)
        return f"issued '{title}' to {member}"

    def give_back(self, title, member):
        if title not in self.issued.get(member, []):
            return f"{member} does not have '{title}'"
        self.issued[member].remove(title)
        self.books[title] += 1
        return f"{member} returned '{title}'"

    def available(self):
        return {title: n for title, n in self.books.items() if n > 0}

lib = Library()
lib.add_book("Python Basics", 2)
lib.add_book("Algorithms")
print(lib.issue("Algorithms", "Ana"))
print(lib.issue("Algorithms", "Raj"))
print(lib.give_back("Algorithms", "Ana"))
print(lib.available())
