from abc import ABC, abstractmethod

class Invoice:
    def __init__(self, items):
        self.items = items

    def total(self):
        return sum(price * qty for price, qty in self.items)

class InvoicePrinter:
    def show(self, invoice):
        print(f"Invoice total: {invoice.total():.2f}")

class Discount(ABC):
    @abstractmethod
    def apply(self, amount):
        ...

class NoDiscount(Discount):
    def apply(self, amount):
        return amount

class StudentDiscount(Discount):
    def apply(self, amount):
        return amount * 0.8

class Checkout:
    def __init__(self, discount: Discount):
        self.discount = discount

    def pay(self, invoice):
        return self.discount.apply(invoice.total())

invoice = Invoice([(250, 2), (99.5, 1)])
InvoicePrinter().show(invoice)
print(Checkout(NoDiscount()).pay(invoice))
print(Checkout(StudentDiscount()).pay(invoice))
