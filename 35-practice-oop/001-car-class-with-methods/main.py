class Car:
    def __init__(self, brand, max_speed):
        self.brand, self.max_speed, self.speed = brand, max_speed, 0

    def accelerate(self, amount):
        self.speed = min(self.speed + amount, self.max_speed)
        return self

    def brake(self, amount):
        self.speed = max(self.speed - amount, 0)
        return self

    def __str__(self):
        return f"{self.brand} at {self.speed} km/h"

car = Car("Tata", 120)
print(car.accelerate(50).accelerate(90))
print(car.brake(30).brake(500))
