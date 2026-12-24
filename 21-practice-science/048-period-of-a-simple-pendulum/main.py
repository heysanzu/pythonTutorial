import math

def period_of_a_simple_pendulum(length):
    return 2 * math.pi * math.sqrt(length / 9.8)

for length in [1, 0.5, 2.5]:
    print(f"length={length} -> {period_of_a_simple_pendulum(length):.2f}")
