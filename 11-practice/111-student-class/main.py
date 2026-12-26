class Student:
    def __init__(self, name, roll):
        self.name = name
        self.roll = roll
        self.marks = {}

    def add_mark(self, subject, score):
        self.marks[subject] = score

    @property
    def average(self):
        return sum(self.marks.values()) / len(self.marks)

    @property
    def grade(self):
        avg = self.average
        return "A" if avg >= 85 else "B" if avg >= 70 else "C" if avg >= 50 else "F"

    def __str__(self):
        return f"{self.roll} {self.name}: avg {self.average:.1f}, grade {self.grade}"

s = Student("Ana", 17)
for subject, score in (("Python", 92), ("Maths", 78), ("DBMS", 85)):
    s.add_mark(subject, score)
print(s)
