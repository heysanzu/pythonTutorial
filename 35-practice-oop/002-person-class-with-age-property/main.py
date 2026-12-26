class Person:
    def __init__(self, name, birth_year):
        self.name, self.birth_year = name, birth_year

    @property
    def age(self):
        return 2026 - self.birth_year

    @property
    def is_adult(self):
        return self.age >= 18

for p in (Person("Ana", 2003), Person("Raj", 2012)):
    print(p.name, p.age, p.is_adult)
