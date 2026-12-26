class Engine:
    def __init__(self, hp): self.hp = hp
    def start(self): return f"engine {self.hp} hp running"

class Car:
    def __init__(self, hp):
        self.engine = Engine(hp)

    def start(self):
        return "car: " + self.engine.start()

print(Car(150).start())
