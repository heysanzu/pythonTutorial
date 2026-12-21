class Vehicle:
    wheels = 4

    def __init__(self, brand, speed):
        self.brand, self.speed = brand, speed

    def travel_time(self, distance):
        return distance / self.speed

    def describe(self):
        return f"{self.brand} with {self.wheels} wheels at {self.speed} km/h"

class Bike(Vehicle):
    wheels = 2

class Truck(Vehicle):
    def __init__(self, brand, speed, load):
        super().__init__(brand, speed)
        self.load = load

    def describe(self):
        return super().describe() + f", carries {self.load} tonnes"

for vehicle in (Vehicle("Maruti", 80), Bike("Hero", 50), Truck("Tata", 60, 12)):
    print(vehicle.describe(), "| 120 km takes", round(vehicle.travel_time(120), 1), "h")
