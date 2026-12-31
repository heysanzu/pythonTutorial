data = {
    "user": {"name": "Sam", "skills": ["python", "sql"], "address": {"city": "Patna", "pin": "800001"}},
    "active": True,
}
print(data["user"]["name"], data["user"]["skills"][0], data["user"]["address"]["city"])
data["user"]["address"]["city"] = "Delhi"
print(data["user"]["address"])
print(data.get("settings", {}).get("theme", "light"))

students = {}
students.setdefault("Ana", {})["maths"] = 90
students.setdefault("Ana", {})["python"] = 95
students.setdefault("Raj", {})["maths"] = 70
print(students)
