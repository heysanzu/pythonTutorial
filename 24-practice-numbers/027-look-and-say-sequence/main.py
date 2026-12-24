from itertools import groupby

term = "1"
for _ in range(8):
    print(term)
    term = "".join(str(len(list(g))) + k for k, g in groupby(term))
