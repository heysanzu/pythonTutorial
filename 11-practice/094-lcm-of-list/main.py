import math
from functools import reduce

def lcm_all(numbers):
    return reduce(lambda a, b: a * b // math.gcd(a, b), numbers)

print(lcm_all([4, 6, 8]))
print(lcm_all(range(1, 11)))
print(math.lcm(4, 6, 8))
