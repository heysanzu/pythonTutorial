age, has_ticket = 20, True
print(age >= 18 and has_ticket)
print(age < 18 or has_ticket)
print(not has_ticket)

for a in (True, False):
    for b in (True, False):
        print(a, b, "and:", a and b, "or:", a or b)

print("hello" and 0, "" or "default", None or [] or "last")

def noisy():
    print("noisy was called")
    return True

print(False and noisy())
print(True and noisy())
