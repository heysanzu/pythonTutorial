import math

class Shape:
    def area(self):
        raise NotImplementedError

class Circle(Shape):
    def __init__(self, r):
        self.r = r

    def area(self):
        return math.pi * self.r ** 2

class Square(Shape):
    def __init__(self, side):
        self.side = side

    def area(self):
        return self.side ** 2

class Triangle(Shape):
    def __init__(self, base, height):
        self.base, self.height = base, height

    def area(self):
        return 0.5 * self.base * self.height

shapes = [Circle(3), Square(4), Triangle(6, 5)]
for shape in shapes:
    print(f"{type(shape).__name__:<9}{shape.area():>8.2f}")
print("largest:", type(max(shapes, key=lambda s: s.area())).__name__)
