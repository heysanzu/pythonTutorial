def say_hello():
    print("Hello!")

def greet(name):
    print("Hello,", name)

say_hello()
greet("Sam")
greet("Ana")

for person in ["Raj", "Lee"]:
    greet(person)

print(type(greet).__name__, greet.__name__)
