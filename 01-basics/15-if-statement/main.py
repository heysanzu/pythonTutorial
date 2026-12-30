temperature = 34
if temperature > 30:
    print("It is hot today")
print("This line always runs")

marks = 35
if marks >= 40:
    print("This is skipped because the condition is False")

items = []
if items:
    print("not shown, an empty list is false")
if not items:
    print("the list is empty")

name = "Ana"
if name:
    print("hello", name)
