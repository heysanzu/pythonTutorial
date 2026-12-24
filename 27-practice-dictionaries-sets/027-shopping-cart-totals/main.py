prices = {"pen": 10, "notebook": 45, "bag": 650}
cart = {"pen": 3, "notebook": 2, "bag": 1}
total = 0
for item, qty in cart.items():
    line = prices[item] * qty
    total += line
    print(f"{item:<10}{qty} x {prices[item]:>4} = {line:>5}")
print("total:", total)
