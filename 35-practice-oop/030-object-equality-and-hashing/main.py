class Point:
    def __init__(self, x, y):
        self.x, self.y = x, y

    def __eq__(self, o):
        return (self.x, self.y) == (o.x, o.y)

    def __hash__(self):
        return hash((self.x, self.y))

grid = {Point(1, 2): "a", Point(3, 4): "b"}
print(grid[Point(1, 2)], len({Point(1, 1), Point(1, 1), Point(2, 2)}))
