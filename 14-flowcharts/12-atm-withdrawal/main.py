PIN = 4321

def withdraw(pin, amount, balance):
    if pin != PIN:
        return "Wrong PIN", balance
    if amount > balance:
        return "Insufficient balance", balance
    if amount % 100 != 0:
        return "Enter a multiple of 100", balance
    return "Collect cash", balance - amount

print(withdraw(1111, 500, 2000))
print(withdraw(4321, 5000, 2000))
print(withdraw(4321, 250, 2000))
print(withdraw(4321, 500, 2000))
