sales = {"north": 120, "south": 95, "east": 210, "west": 180}
best = max(sales, key=sales.get)
print(best, sales[best])
