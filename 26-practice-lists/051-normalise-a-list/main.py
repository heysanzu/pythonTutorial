data = [10, 20, 30, 40, 50]
low, high = min(data), max(data)
print([round((x - low) / (high - low), 2) for x in data])
