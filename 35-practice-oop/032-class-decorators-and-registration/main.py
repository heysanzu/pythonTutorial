registry = {}

def register(cls):
    registry[cls.__name__.lower()] = cls
    return cls

@register
class Dog:
    def speak(self): return "woof"

@register
class Cat:
    def speak(self): return "meow"

print({name: cls().speak() for name, cls in registry.items()})
