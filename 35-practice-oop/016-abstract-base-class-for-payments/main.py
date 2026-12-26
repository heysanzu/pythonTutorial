from abc import ABC, abstractmethod

class Payment(ABC):
    @abstractmethod
    def pay(self, amount): ...

class Card(Payment):
    def pay(self, amount):
        return f"paid {amount} by card"

class Upi(Payment):
    def pay(self, amount):
        return f"paid {amount} by UPI"

for method in (Card(), Upi()):
    print(method.pay(250))
try:
    Payment()
except TypeError as error:
    print("Error:", error)
