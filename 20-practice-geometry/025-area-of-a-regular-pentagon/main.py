import math

def area_of_a_regular_pentagon(side):
    return 0.25 * math.sqrt(5 * (5 + 2 * math.sqrt(5))) * side ** 2

for side in [2, 5, 10]:
    print(f"side={side} -> {area_of_a_regular_pentagon(side):.2f}")
