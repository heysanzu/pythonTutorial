class InsufficientFunds(Exception):
    pass

class Account:
    def __init__(self, owner, balance=0):
        self.owner = owner
        self.balance = balance
        self.history = []

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("deposit must be positive")
        self.balance += amount
        self.history.append(("deposit", amount))

    def withdraw(self, amount):
        if amount > self.balance:
            raise InsufficientFunds(f"balance {self.balance}, requested {amount}")
        self.balance -= amount
        self.history.append(("withdraw", amount))

account = Account("Sam", 1000)
account.deposit(500)
account.withdraw(300)

try:
    account.withdraw(5000)
except InsufficientFunds as error:
    print("Declined:", error)

print(account.balance)
for kind, amount in account.history:
    print(f"{kind:<9}{amount:>6}")
