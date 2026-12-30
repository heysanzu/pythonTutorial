text = "25"
number = int(text) + 5
print(number, type(number).__name__)

print(int(3.9), round(3.9), float("2.5"), str(100) + "%")
print(bool(0), bool(""), bool([]), bool(None))
print(bool(1), bool("a"), bool([0]))

for item in ("42", "4.2", "abc"):
    try:
        print(item, "->", int(item))
    except ValueError as error:
        print(item, "-> cannot convert:", error)
