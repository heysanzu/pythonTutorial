import statistics

heights = [150, 160, 170, 180, 190]
weights = [50, 60, 55, 80, 95]
for name, data in (("heights", heights), ("weights", weights)):
    print(name, round(statistics.pstdev(data) / statistics.mean(data) * 100, 2), "%")
