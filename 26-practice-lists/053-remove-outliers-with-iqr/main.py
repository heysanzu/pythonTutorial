import statistics

data = [10, 12, 11, 13, 12, 95, 11, 10, 14, -40]
q1, _, q3 = statistics.quantiles(data, n=4)
iqr = q3 - q1
print([x for x in data if q1 - 1.5 * iqr <= x <= q3 + 1.5 * iqr])
