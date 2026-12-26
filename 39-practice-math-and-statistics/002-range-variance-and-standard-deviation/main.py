import math

data = [2, 4, 4, 4, 5, 5, 7, 9]
mean = sum(data) / len(data)
pop_var = sum((x - mean) ** 2 for x in data) / len(data)
sample_var = sum((x - mean) ** 2 for x in data) / (len(data) - 1)
print("range:", max(data) - min(data))
print("population:", round(pop_var, 3), round(math.sqrt(pop_var), 3))
print("sample:    ", round(sample_var, 3), round(math.sqrt(sample_var), 3))
