from itertools import groupby

data = [1, 3, 5, 2, 4, 7, 9, 6]
print([(k, list(g)) for k, g in groupby(data, key=lambda n: n % 2 == 0)])
