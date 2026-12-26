import math

class Vector:
    def __init__(self, x, y):
        self.x, self.y = x, y

    def __add__(self, o): return Vector(self.x + o.x, self.y + o.y)
    def __mul__(self, k): return Vector(self.x * k, self.y * k)
    def __abs__(self): return math.hypot(self.x, self.y)
    def __repr__(self): return f"Vector({self.x}, {self.y})"

v = Vector(3, 4)
print(v + Vector(1, 1), v * 2, abs(v))
