def price_before(kind, amount):
    if kind == "student":
        return amount - amount * 0.20
    if kind == "senior":
        return amount - amount * 0.30
    if kind == "member":
        return amount - amount * 0.10
    return amount

DISCOUNTS = {"student": 0.20, "senior": 0.30, "member": 0.10}

def price_after(kind, amount):
    return amount * (1 - DISCOUNTS.get(kind, 0))

for kind in ("student", "senior", "member", "guest"):
    print(kind, price_before(kind, 500), price_after(kind, 500))
