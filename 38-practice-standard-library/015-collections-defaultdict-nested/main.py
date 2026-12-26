from collections import defaultdict

sales = defaultdict(lambda: defaultdict(int))
for region, product, qty in (("north", "pen", 5), ("north", "ink", 2), ("south", "pen", 7), ("north", "pen", 1)):
    sales[region][product] += qty
print({r: dict(p) for r, p in sales.items()})
