students = {
    "Ana": [88, 92, 79],
    "Raj": [65, 70, 58],
    "Lee": [95, 91, 98],
    "Mia": [45, 52, 38],
}

def grade(score):
    for limit, letter in ((90, "A"), (75, "B"), (60, "C"), (40, "D")):
        if score >= limit:
            return letter
    return "F"

averages = {name: sum(marks) / len(marks) for name, marks in students.items()}
for name, avg in averages.items():
    print(f"{name:<5}{avg:>6.1f}  {grade(avg)}")

topper = max(averages, key=averages.get)
print("topper:", topper)
