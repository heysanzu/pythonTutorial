student = {"name": "Sam", "age": 21}
print(student["name"], student.get("city", "unknown"))
student["city"] = "Patna"
student["age"] = 22
print(student, len(student))
del student["age"]
print(student, "name" in student, "Sam" in student)

try:
    print(student["phone"])
except KeyError as error:
    print("KeyError:", error)

print(dict(a=1, b=2), dict([("x", 10), ("y", 20)]))
