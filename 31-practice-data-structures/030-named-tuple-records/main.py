from collections import namedtuple

Point = namedtuple("Point", "x y")
Student = namedtuple("Student", ["name", "marks"])
p = Point(3, 4)
s = Student("Ana", [88, 92])
print(p, p.x + p.y, p._replace(x=10))
print(s.name, sum(s.marks) / len(s.marks))
