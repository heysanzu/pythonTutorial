data = sorted([15, 20, 35, 40, 50, 55, 60, 70, 85, 95])
for p in (25, 50, 90):
    index = round(p / 100 * (len(data) - 1))
    print(f"{p}th percentile: {data[index]}")
