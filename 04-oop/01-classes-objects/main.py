class BankAccount:
    bank_name = "Sanzu Bank"

    def __init__(self, owner, balance=0):
        self.owner = owner
        self._balance = balance

    @property
    def balance(self):
        return self._balance

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Amount must be positive")
        self._balance += amount

    def withdraw(self, amount):
        if amount > self._balance:
            raise ValueError("Insufficient funds")
        self._balance -= amount

    @classmethod
    def with_bonus(cls, owner):
        return cls(owner, 100)

account = BankAccount("Sam", 500)
account.deposit(250)
account.withdraw(100)
print(account.owner, account.balance)
print(BankAccount.with_bonus("Ana").balance)
