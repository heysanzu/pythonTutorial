data = [10, 20, 30, 40, 50, 60]
k = 3
print([round(sum(data[i:i + k]) / k, 2) for i in range(len(data) - k + 1)])
