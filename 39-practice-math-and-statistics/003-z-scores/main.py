import statistics

data = [50, 60, 70, 80, 90, 100, 40]
mean, sd = statistics.mean(data), statistics.pstdev(data)
for x in data:
    print(x, round((x - mean) / sd, 2))
