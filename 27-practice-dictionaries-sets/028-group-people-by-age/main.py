people = {"Ana": 17, "Raj": 25, "Lee": 34, "Mia": 41, "Sam": 19, "Zoe": 62}
groups = {}
for name, age in people.items():
    bracket = "under 20" if age < 20 else "20-39" if age < 40 else "40+"
    groups.setdefault(bracket, []).append(name)
print(groups)
