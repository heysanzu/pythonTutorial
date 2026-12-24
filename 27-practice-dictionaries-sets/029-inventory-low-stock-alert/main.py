stock = {"pen": 4, "notebook": 40, "eraser": 2, "ruler": 15, "glue": 0}
low = sorted((qty, item) for item, qty in stock.items() if qty < 10)
for qty, item in low:
    print(f"{item}: only {qty} left")
