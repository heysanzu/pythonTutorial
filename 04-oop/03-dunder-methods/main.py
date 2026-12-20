from dataclasses import dataclass

class Vector:
    def __init__(self, x, y):
        self.x, self.y = x, y

    def __add__(self, other):
        return Vector(self.x + other.x, self.y + other.y)

    def __eq__(self, other):
        return (self.x, self.y) == (other.x, other.y)

    def __repr__(self):
        return f"Vector({self.x}, {self.y})"

print(Vector(1, 2) + Vector(3, 4))
print(Vector(1, 1) == Vector(1, 1))

@dataclass(order=True)
class Item:
    name: str
    price: float = 0.0

print(Item("pen", 10), Item("pen", 10) < Item("pencil", 5))
