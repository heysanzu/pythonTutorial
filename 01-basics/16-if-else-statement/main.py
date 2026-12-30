marks = 62
if marks >= 40:
    print("Pass")
else:
    print("Fail")

for n in (7, 12, 0, -3):
    if n % 2 == 0:
        print(n, "is even")
    else:
        print(n, "is odd")

age = 16
if age >= 18:
    print("You can vote")
else:
    print(f"You can vote in {18 - age} years")
