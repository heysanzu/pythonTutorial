class Config:
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance.values = {}
        return cls._instance

a, b = Config(), Config()
a.values["debug"] = True
print(a is b, b.values)

class Dog:
    def speak(self): return "Woof"

class Cat:
    def speak(self): return "Meow"

def animal_factory(kind):
    return {"dog": Dog, "cat": Cat}[kind]()

print(animal_factory("cat").speak())

class EventBus:
    def __init__(self):
        self.listeners = {}

    def subscribe(self, event, handler):
        self.listeners.setdefault(event, []).append(handler)

    def publish(self, event, data):
        for handler in self.listeners.get(event, []):
            handler(data)

bus = EventBus()
bus.subscribe("order", lambda d: print("email sent for", d))
bus.subscribe("order", lambda d: print("stock updated for", d))
bus.publish("order", "#1001")

discounts = {"none": lambda p: p, "student": lambda p: p * 0.8, "sale": lambda p: p - 50}
print({name: fn(500) for name, fn in discounts.items()})
