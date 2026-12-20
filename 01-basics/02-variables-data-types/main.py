age = 21
height = 5.9
name = "Shahnewaz"
is_student = True
nothing = None

for value in (age, height, name, is_student, nothing):
    print(value, "->", type(value).__name__)

# type conversion
text_number = "100"
total = int(text_number) + 50
print(total)

# multiple assignment and swapping
a, b = 1, 2
a, b = b, a
print(a, b)
