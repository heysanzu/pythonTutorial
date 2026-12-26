class Square:
    def __init__(self, s): self.s = s
    def area(self): return self.s ** 2

class Rectangle:
    def __init__(self, w, h): self.w, self.h = w, h
    def area(self): return self.w * self.h

def make(kind, *args):
    return {"square": Square, "rectangle": Rectangle}[kind](*args)

print(make("square", 4).area(), make("rectangle", 3, 5).area())
