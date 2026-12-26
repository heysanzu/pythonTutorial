from itertools import accumulate
import operator

data = [3, 1, 4, 1, 5, 9, 2, 6]
print(list(accumulate(data)))
print(list(accumulate(data, max)))
print(list(accumulate(range(1, 8), operator.mul)))
