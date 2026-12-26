import math

class Circle:
    def __init__(self, radius):
        self.radius = radius

    @property
    def area(self):
        return math.pi * self.radius ** 2

    @property
    def circumference(self):
        return 2 * math.pi * self.radius

c = Circle(3)
print(round(c.area, 2), round(c.circumference, 2))
c.radius = 5
print(round(c.area, 2), round(c.circumference, 2))
