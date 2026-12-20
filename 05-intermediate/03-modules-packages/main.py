import math
import random
from collections import Counter

from mathtools import add, multiply

print(add(2, 3), multiply(4, 5))
print(math.sqrt(144), math.pi)
print(random.choice(["a", "b", "c"]))
print(Counter("mississippi").most_common(2))

if __name__ == "__main__":
    print("running directly")
