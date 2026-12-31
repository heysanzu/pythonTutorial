import timeit

data_list = list(range(100_000))
data_set = set(data_list)
slow = timeit.timeit(lambda: 99_999 in data_list, number=200)
fast = timeit.timeit(lambda: 99_999 in data_set, number=200)
print("set lookup is faster than list lookup:", fast < slow)

record = ("Ana", 21, "Patna")
lookup = {"Ana": 21, "Raj": 25}
unique_names = {"Ana", "Raj", "Ana"}
print(record, lookup["Raj"], sorted(unique_names))
