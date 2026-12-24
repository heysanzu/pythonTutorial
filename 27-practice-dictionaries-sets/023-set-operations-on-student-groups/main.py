python = {"Ana", "Raj", "Lee", "Mia"}
maths = {"Raj", "Mia", "Sam", "Zoe"}
print("both:", sorted(python & maths))
print("only python:", sorted(python - maths))
print("either:", sorted(python | maths))
print("only one:", sorted(python ^ maths))
