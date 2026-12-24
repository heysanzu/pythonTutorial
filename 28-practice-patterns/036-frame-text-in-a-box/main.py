def box(text):
    line = "+" + "-" * (len(text) + 2) + "+"
    print(line)
    print(f"| {text} |")
    print(line)

box("Python is fun")
box("Zero to hero")
