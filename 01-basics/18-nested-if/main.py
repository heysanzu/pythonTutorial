def entry(age, has_id):
    if age >= 18:
        if has_id:
            return "Entry allowed"
        else:
            return "Show your ID"
    else:
        return "Too young"

for age, has_id in ((20, True), (20, False), (15, True)):
    print(age, has_id, "->", entry(age, has_id))

a, b, c = 7, 12, 9
if a > b:
    if a > c:
        print("a is the largest")
    else:
        print("c is the largest")
else:
    if b > c:
        print("b is the largest")
    else:
        print("c is the largest")

age, has_id = 20, True
print("same result with and:", "Entry allowed" if age >= 18 and has_id else "No entry")
