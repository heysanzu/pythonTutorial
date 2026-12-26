class Positive:
    def __set_name__(self, owner, name):
        self.name = "_" + name

    def __get__(self, obj, owner):
        return getattr(obj, self.name)

    def __set__(self, obj, value):
        if value <= 0:
            raise ValueError("must be positive")
        setattr(obj, self.name, value)

class Rectangle:
    width = Positive()
    height = Positive()

    def __init__(self, w, h):
        self.width, self.height = w, h

r = Rectangle(3, 4)
print(r.width * r.height)
try:
    r.width = -1
except ValueError as error:
    print("Error:", error)
