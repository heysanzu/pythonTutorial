import math

for x in range(0, 24):
    position = round(10 + 9 * math.sin(x / 2))
    print(" " * position + "*")
