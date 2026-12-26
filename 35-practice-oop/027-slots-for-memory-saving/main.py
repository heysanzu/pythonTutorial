import sys

class Plain:
    def __init__(self): self.x, self.y = 1, 2

class Slim:
    __slots__ = ("x", "y")
    def __init__(self): self.x, self.y = 1, 2

print(hasattr(Plain(), "__dict__"), hasattr(Slim(), "__dict__"))
try:
    Slim().z = 3
except AttributeError as error:
    print("Error:", error)
