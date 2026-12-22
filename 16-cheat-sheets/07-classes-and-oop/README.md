# Classes and OOP Cheat Sheet

Blueprints for objects.

## A class
```python
class Account:
    bank = "Sanzu Bank"                    # class attribute, shared

    def __init__(self, owner, balance=0):  # constructor
        self.owner = owner                 # instance attributes
        self._balance = balance

    @property
    def balance(self):
        return self._balance

    def deposit(self, amount):
        self._balance += amount
        return self

    @classmethod
    def with_bonus(cls, owner):
        return cls(owner, 100)

    @staticmethod
    def valid(amount):
        return amount > 0

    def __str__(self):
        return f"{self.owner}: {self._balance}"
```

## Inheritance
```python
class Savings(Account):
    def __init__(self, owner, balance=0, rate=0.04):
        super().__init__(owner, balance)
        self.rate = rate
```

## Special methods
| Method | Triggered by |
|--------|--------------|
| `__init__` | creating an object |
| `__str__`, `__repr__` | `print(obj)`, debugging |
| `__len__` | `len(obj)` |
| `__getitem__` | `obj[i]` |
| `__eq__`, `__lt__` | `==`, `<` |
| `__add__` | `obj + other` |
| `__iter__`, `__next__` | looping over the object |
| `__enter__`, `__exit__` | the `with` statement |

## Quick reference
| Idea | Meaning |
|------|---------|
| Encapsulation | keep data and the methods that use it together |
| Inheritance | a child class reuses a parent class |
| Polymorphism | same method name, different behaviour |
| Abstraction | hide details, show a simple interface |

## Dataclass shortcut
```python
from dataclasses import dataclass

@dataclass
class Point:
    x: float
    y: float = 0.0

print(Point(1, 2))
```
