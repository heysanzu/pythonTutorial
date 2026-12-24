from itertools import accumulate
import operator

print(list(accumulate([1, 2, 3, 4, 5], operator.mul)))
