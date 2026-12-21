def f(l, t):
    r = []
    for i in l:
        if i["a"] >= t:
            if i["s"] == "p":
                r.append(i["n"])
    return r

def names_of_passed_students(students, pass_mark):
    names = []
    for student in students:
        if student["status"] != "present":
            continue
        if student["marks"] >= pass_mark:
            names.append(student["name"])
    return names

data = [
    {"name": "Ana", "marks": 82, "status": "present"},
    {"name": "Raj", "marks": 35, "status": "present"},
    {"name": "Lee", "marks": 91, "status": "absent"},
]
print(names_of_passed_students(data, 40))
