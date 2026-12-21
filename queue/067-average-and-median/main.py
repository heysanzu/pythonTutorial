import statistics

def mean(values):
    return sum(values) / len(values)

def median(values):
    ordered = sorted(values)
    middle = len(ordered) // 2
    if len(ordered) % 2:
        return ordered[middle]
    return (ordered[middle - 1] + ordered[middle]) / 2

for data in ([3, 1, 4, 1, 5], [10, 20, 30, 40], [1, 2, 3, 100]):
    print(data, mean(data), median(data), statistics.median(data))
