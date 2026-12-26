from functools import total_ordering

@total_ordering
class Rectangle:
    def __init__(self, width, height):
        self.width, self.height = width, height

    def area(self):
        return self.width * self.height

    def perimeter(self):
        return 2 * (self.width + self.height)

    def is_square(self):
        return self.width == self.height

    def __eq__(self, other):
        return self.area() == other.area()

    def __lt__(self, other):
        return self.area() < other.area()

    def __repr__(self):
        return f"Rectangle({self.width}, {self.height})"

a, b = Rectangle(4, 5), Rectangle(3, 7)
print(a.area(), a.perimeter(), a.is_square())
print(a < b, a > b, a == Rectangle(2, 10))
print(sorted([a, b, Rectangle(1, 1)]))
