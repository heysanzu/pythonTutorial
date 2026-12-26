from functools import reduce
from operator import xor

print(reduce(xor, [4, 1, 2, 1, 2]))
print(reduce(xor, [7, 3, 5, 3, 5, 9, 9]))
