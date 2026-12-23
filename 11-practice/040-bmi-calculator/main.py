def bmi(weight_kg, height_m):
    return weight_kg / height_m ** 2

def category(value):
    for limit, label in ((18.5, "underweight"), (25, "normal"), (30, "overweight")):
        if value < limit:
            return label
    return "obese"

for weight, height in ((50, 1.70), (68, 1.72), (82, 1.65), (105, 1.75)):
    value = bmi(weight, height)
    print(f"{weight:>4} kg {height:.2f} m  BMI {value:5.1f}  {category(value)}")
