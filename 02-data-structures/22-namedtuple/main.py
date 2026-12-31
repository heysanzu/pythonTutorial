from collections import namedtuple

Point = namedtuple("Point", ["x", "y"])
p = Point(3, 4)
print(p, p.x, p[1], p._asdict())
print(p._replace(x=10))

x, y = p
print(x + y)

Student = namedtuple("Student", "name marks")
s = Student("Ana", [88, 92])
print(s.name, sum(s.marks) / len(s.marks))

try:
    p.x = 9
except AttributeError as error:
    print("AttributeError:", error)
