import heapq

lists = [[1, 4, 9], [2, 3, 10], [0, 5, 6, 12]]
print(list(heapq.merge(*lists)))
