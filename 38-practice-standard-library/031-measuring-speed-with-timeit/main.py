import timeit

loop = timeit.timeit("r = []\nfor i in range(1000): r.append(i * i)", number=300)
comp = timeit.timeit("[i * i for i in range(1000)]", number=300)
print("comprehension is faster:", comp < loop)
