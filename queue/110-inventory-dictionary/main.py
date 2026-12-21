inventory = {"pen": 50, "notebook": 20, "eraser": 5}

def restock(item, quantity):
    inventory[item] = inventory.get(item, 0) + quantity

def sell(item, quantity):
    if inventory.get(item, 0) < quantity:
        return f"not enough {item}"
    inventory[item] -= quantity
    return f"sold {quantity} {item}"

def low_stock(limit=10):
    return [item for item, qty in inventory.items() if qty < limit]

print(sell("pen", 10))
print(sell("eraser", 8))
restock("eraser", 20)
restock("ruler", 15)
print(inventory)
print("low stock:", low_stock())
