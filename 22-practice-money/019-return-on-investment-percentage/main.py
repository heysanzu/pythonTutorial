def return_on_investment_percentage(gain, cost):
    return gain / cost * 100

for gain, cost in [(2500, 10000), (800, 5000), (120, 400)]:
    print(f"gain={gain}, cost={cost} -> {return_on_investment_percentage(gain, cost):.2f}")
